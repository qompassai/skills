---
name: dev-python-pytorch-run-training-jobs
description: >-
  Run a PyTorch training-class job on primo as a gated workflow: qualify the job (model, data provenance, metric, keep/reject bar), select the GPU by name or UUID — never by nvidia-smi index, the trap that OOM'd the 2026-11-28 Whisper run — admit heavy runs through the primo broker, freeze the contract and the train/eval split, smoke on a small slice, run with checkpoint and resume, and close with an eval gate and a run record. Worked classes are transcription runs and synthetic-data generation-and-scoring runs only. Use when standing up, running, or resuming a training or fine-tuning job. Trigger keywords: PyTorch training, fine-tuning, checkpoint, resume, Whisper transcription, synthetic training data, CUDA device, training run.
license: MIT
compatibility: >
  Requires a uv-managed Python environment with torch on primo, a named GPU verified by torch device probe, and broker admission for heavy runs. Native route only: no Docker/Podman, no hosted training services.
metadata:
  origin_lane: skills-gap-audit-20261231
  content_label: sfw
---

# PyTorch — run training jobs (workflow shell)

One job: stand a PyTorch training-class job up, run it, and close it with an eval gate and a run record. This is the workflow shell *around* the existing optimisation cluster — `dev-python-pytorch-adopt-cuda-graphs`, `-offload-to-cpu`, `-optimize-moe`, `-pack-sequences`, `-tune-memory` own technique and are loaded on their stated conditions; this skill teaches no optimisation technique of its own.

Evidence classes only: (a) transcription runs (Whisper-class) and (b) self-generated synthetic-data generation-and-scoring runs (standing scope, hatch `the hatch long-term memory file`: estate models generate, estate verifiers score; in audio the verifier's target is the spec, never resemblance to a real performer's timbre or identity). No other worked example is claimed.

## Procedure

1. **Qualify the job before any run.** Name: the model and its source, the data and its provenance (for synthetic data: the generator, the generating spec, and the verifier that will score against that spec), the objective metric, and the keep/reject bar the eval gate will apply. A job that cannot state its bar does not start.
2. **Select the device by name, never by index.** On primo, torch enumerates the A6000 as `cuda:0` and the 4070 Laptop as `cuda:1` — the *opposite* of nvidia-smi's order. This trap OOM'd the 2026-11-28 Whisper large-v3 run: launched with `CUDA_VISIBLE_DEVICES=1` intending the A6000, it landed on the 8 GB 4070 and OOM'd on all 10 files of its first batch (record: hatch `the hatch tools-note file`). Rule: choose the card by `torch.cuda.get_device_name()` / UUID probe, state the card's name beside every reported number, and verify the probe output before the run starts.
3. **Admit heavy runs through the broker.** A training-class run on primo is heavy compute: it goes through the primo heavy-compute broker under its standing rules (one brokered job at a time, admission RAM floor). No side runs around the broker.
4. **Freeze the contract.** Using the `dev-python-pytorch-optimize-moe` skeleton: fixed data and split, batch and sequence facts, the correctness/quality check that must keep passing, the metric and its measurement method. The train/eval split is fixed here and does not move mid-run; eval data never trains.
5. **Smoke on a small slice first.** A short run over a named small slice proves the pipeline end to end — data loads, the loop steps, a checkpoint writes and reloads, the eval gate executes — before any full run is admitted.
6. **Run with checkpoint and resume.** Checkpoints at a named cadence to a named directory, each with the step, the contract facts, and the code/config identity needed to resume. A run that cannot resume from its last checkpoint is re-run from zero on failure — say so in the record if that is the shape.
7. **Close with the eval gate and the run record.** Evaluate on the frozen eval split with the frozen method; the keep/reject decision follows step 1's bar, not a post-hoc impression. The record carries: job qualification, device name/UUID for every number, contract, checkpoint facts, eval result, decision, and the artefacts' homes.

## Dynamic tool loading

Minimal default: `uv`, `python3` with torch, the broker route for heavy runs. Loads on stated conditions only: the five optimisation skills, each on its own stated condition (memory pressure → tune-memory/offload-to-cpu; sequence packing → pack-sequences; graph capture → adopt-cuda-graphs; structured tuning → optimize-moe); transcription tooling only for a transcription-class job.

## Gate

- Device probe printed and matched to the intended card by name before the run.
- Smoke slice completed end to end, including a checkpoint write and reload.
- Full run completed (or its failure recorded with the step it reached).
- Eval gate executed on the frozen split; keep/reject decision recorded against the pre-stated bar.
- Run record complete: every number in it names its device.

## Pitfalls

- **Device selection by nvidia-smi index** — the primo enumeration trap; the run lands on the wrong card and OOMs or silently measures the small card. Catch: step 2's by-name probe.
- **Eval split that moves, or eval data that trained** — the gate measures memorisation, not the job. Catch: step 4's freeze.
- **No smoke slice** — a pipeline defect is discovered at full-run cost. Catch: step 5.
- **Checkpoints that cannot resume** — a late failure costs the whole run. Catch: step 6's reload proof in the smoke.
- **A number with no device named** — incomparable across cards and across days. Catch: step 7's record rule.
- **Technique shopping mid-run** — optimisation changes inside a run destroy its contract. Catch: technique loads happen between runs, on the optimisation skills' own conditions.

## Guardrails

- Preconditions: a training-class job in one of the two evidenced classes, with model, data provenance, metric and keep/reject bar named or explicitly assumed on the record
- Forbidden: device selection by nvidia-smi index; training on the eval split; a container (Docker/Podman) execution route — the estate route is native uv + torch on the named card; hosted training services; optimisation technique taught here (the five existing skills own it); a general data-science/pandas/NumPy workflow (no estate artefact demands one — that non-claim stands)
- Stop conditions: the device probe does not match the intended card; the smoke slice fails; the eval gate cannot execute — the job does not count until the gate closes it
- Owner-escalation acts: a new training class beyond transcription and synthetic-data runs, or a verifier target based on resemblance to a real performer — named and escalated, never assumed

## Outputs

- Artefacts: the run's checkpoints, its eval output, and the run record; for synthetic runs, the generated data plus its generator/spec identity and verifier scores
- Homes: the job's own tree under work; checkpoints in the run's named checkpoint directory
- Formats: run record with device name/UUID beside every number; keep/reject stated against the pre-stated bar
- Verification: the full gate above, reported from real runs
- Failure output: the failing gate step and where the run stopped; a run with no eval-gate result is reported as ungated, not as kept

---
name: tao-finetune-run-model
description: Fine-tune a Hugging Face model with project discipline — research the model's current recommended route before writing code, pass a 1-step smoke gate before any real run, recover from errors with minimal changes, and emit a rerun script that reproduces the run exactly. Use for project fine-tuning work (LoRA/SFT) on primo.
metadata:
  domain: software-development
  content_label: privileged-ops
compatibility: Requires primo for project fine-tuning runs — a brokered GPU under the heavy-compute rules, the model's current Hugging Face documentation and library route read at run time, and the project model-intake gate passed before any model load; checkpoints stay local unless a publish act is separately authorised.
---

<!-- Provenance: adapted from NVIDIA skill `tao-finetune-huggingface-model` (github.com/NVIDIA/skills @ 1c25de31e8c7b7beadace9a26f6d733c0cb90b43); per-skill licence not visible in the portion reviewed — repo-level Apache-2.0 (code) / CC-BY-4.0 (docs) applies. Two source behaviours are deliberately NOT carried over: its NGC-container execution route, and its default `push_to_hub=True` — project checkpoints stay local unless a publish act is separately authorised. -->

# HF fine-tune discipline

## 1. Research before code

Model cards and recipes move. Before writing training code, read the model's current documentation and the library's current recommended path (versions pinned in the record). Training code written from memory against a moved API wastes the run; the research step is minutes, the wasted run is hours.

## 2. The 1-step smoke gate

Before any real run: exactly one training step (or the smallest step the framework allows) on real data, end to end — data loading, forward, backward, optimiser step, checkpoint write, checkpoint load. The smoke gate exists to kill environment, shape, dtype, and serialisation bugs at minute cost. A run that has not passed its smoke gate does not get a GPU-hour budget.

## 3. Minimal-change error recovery

When a run fails: change one thing, the smallest thing the error implicates, and record the change. Wholesale rewrites after a failure destroy the evidence of what was wrong and usually import a second bug. If three minimal changes fail, stop and re-derive from the error, not from the last change.

## 4. Rerun emission

Every completed run emits a rerun script: the exact command, environment, data paths/hashes, and seed that produced it. The script is the reproducibility claim; a run that cannot be re-emitted was not recorded well enough to trust.

## 5. The training workflow form (adopted 2026-12-27)

The project form of the scenario-model-training workflow
(scenario census 2026-12-27, candidate R5; user ruling
2026-12-27 "Commission all nine"). Four rules govern
whether and how a training run happens at all; §§1–4
above govern its execution once approved. On twilight,
the gated surface of record, `track_plan` is the quote
act, `finetune_run` the launch act, and
`dataset_manifest_create` the dataset freeze; torori's
voice training follows the same form with its local
trainers.

### 5.1 Reference test before training

Training is the expensive route; the reference route is
the cheap one. Before any run is quoted, run the cheaper
reference route (reference-conditioned generation,
prompting, retrieval — whichever the task's cheap route
is) against the target cases and record where it
demonstrably drifts. Train only when that drift is
measured, not assumed. If the reference route holds,
there is no training run.

### 5.2 Dataset curation — captions name only the variables

Captions and labels name only the variables — what
changes across the set — never the constants the model
should take from the base. The named failure mode: a
"varied" set that is near-duplicates of one source
teaches the captions, not the variables, and the model
learns to reproduce one consistent stranger. Screen for
near-duplicates as part of curation, and freeze the
curated set as a hashed manifest before the quote; a
dataset that changes after the quote voids it.

### 5.3 Per-epoch preview prompts — the epoch is picked

Every multi-epoch run declares its preview prompts up
front; each epoch publishes previews against them, and
the epoch is picked on that evidence — never defaulted
to the last epoch. Epochs are the linear cost lever:
the quote states the per-epoch cost, so the pick is
also a cost decision.

### 5.4 Quote and launch are separate acts

The quote — configuration plus costed plan — is
produced and approved first. The launch is a second,
separate act, taken after that approval. No launch
rides on a quote's momentum, and an approved quote
approves the configuration it names, not training in
general.

## Project gates

Model intake first (project model gates before any load); checkpoints land in the task's own tree with hashes; publishing anything to the Hub is a separate authorised act, never a training-script default.

## Guardrails

- Preconditions: the model's current documentation and the library's current recommended route are read before training code is written, model intake has passed, and the 1-step smoke gate has passed end to end before any real run is quoted a GPU budget.
- Forbidden: the source skill's NGC-container route and any push_to_hub default — project checkpoints stay local unless a publish act is separately authorised; wholesale rewrites after a failure (one minimal change, recorded); training when the cheaper reference route has not been measured for drift.
- Stop conditions: three minimal changes fail against the same error — work stops and the cause is re-derived from the error, not from the last change; the curated dataset changes after the quote — the quote is void.
- user-escalation: the quote is approved before the launch, and the launch is a second, separate act; publishing a checkpoint anywhere is separately authorised, never a script default.

## Outputs

- Artefacts: the trained checkpoint with its hashes, the run record (versions pinned, configuration, seed), and the rerun script — exact command, environment, data paths and hashes, and seed — that reproduces the run.
- Homes: checkpoints land in the task's own tree on primo; nothing is published to the Hub by default.
- Formats: the rerun script is the reproducibility contract; the quote (configuration plus costed plan, per-epoch preview prompts declared) is the approval contract the launch is checked against.
- Verification: the smoke gate passed before the run, the epoch was picked on the declared preview prompts' published previews, and the checkpoint loads from its landed home in the same session.
- Failure output: the failed run's record with its error and the minimal changes tried — never a checkpoint reported from a run whose record cannot re-emit it.

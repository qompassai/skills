---
name: dev-python-pytorch-offload-to-cpu
description: Use CPU offloading (optimizer state, parameters, activations) to fit a PyTorch training or inference job that exceeds GPU memory — knowing what it costs, in what order to offload, and how to verify the job is compute-bound again rather than PCIe-bound. Use on primo when a job OOMs or must fit the 8 GB 4070.
compatibility: >
  Requires PyTorch with CUDA and host RAM for the offloaded state (pinned host memory for async copies). Written for primo's two GPUs — the 46 GiB A6000 (torch cuda:0 under default order) and the 8 GB 4070 — select devices by name or UUID, never by nvidia-smi index. Validation runs over at least 50 steps.
metadata:
  domain: software-development
  language: python
---

<!-- Provenance: adapted from NVIDIA skill `nemo-mbridge-perf-cpu-offloading` (github.com/NVIDIA/skills @ 1c25de31e8c7b7beadace9a26f6d733c0cb90b43); per-skill licence not visible in the portion reviewed — repo-level Apache-2.0 (code) / CC-BY-4.0 (docs) applies. Method re-authored framework-agnostically (the source is Megatron-Bridge-specific). -->

# CPU offloading, in order

Offloading trades GPU memory for PCIe traffic. Offload in this order — cheapest traffic first:

1. **Optimizer state** — touched once per step, large, latency-tolerant. Almost always the right first move.
2. **Gradients / parameters** — moved per step; costs scale with step rate.
3. **Activations** — recompute is usually cheaper than offloading activations; consider activation checkpointing before activation offload.

Before any of it: try `PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True` — a large share of "OOM" is allocator fragmentation, and that fix is free (see `pytorch-memory-tuning`).

## Discipline

- Follow the tuning skeleton (`pytorch-perf-tuning-skeleton` in the MoE-workflow draft's family): freeze the contract, change one variable, validate over a real step count (≥50 steps) — offloading changes steady-state behaviour that a 3-step test will not show.
- Measure step time before and after, and state the trade in the record: GB freed vs % step-time cost. An offload that fits the job but doubles step time may lose to a smaller batch or a different parallel layout — say which alternatives were considered.
- Pinned (page-locked) host memory and async copies are the difference between offloading that overlaps and offloading that serialises; verify overlap in a profile before claiming the cost is understood.

## Primo notes

The two cards are asymmetric (A6000 46/48 GB, 4070 Laptop 8 GB): a config tuned to fit the big card says nothing about the small one. State which card a memory claim was measured on.

## Guardrails

- Preconditions: a job that OOMs or must fit a smaller GPU, after the free fix is tried first (PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True against allocator fragmentation)
- Forbidden: offloading activations before considering activation checkpointing; offloading in the wrong order (optimizer state first, gradients/parameters second, activations last); reporting a fit without stating its step-time cost
- Stop conditions: the offloaded job is PCIe-bound rather than compute-bound, or its step-time cost loses to a smaller batch or a different parallel layout — say so and stop
- Owner-escalation acts: moving a job to a different GPU class estate-wide — a capacity decision surfaced to the Owner, not a tuning step

## Outputs

- Artefacts: the offloading configuration in the skill's order, and the trade record: GB freed against % step-time cost, with the alternatives considered
- Homes: the job's own tree and tuning record
- Formats: step time measured before and after over at least 50 steps; pinned host memory and async copies where the traffic justifies them
- Verification: the job fits the target GPU and is verified compute-bound again rather than PCIe-bound, over the measured run
- Failure output: the trade that loses reported as the result — offload reverted or narrowed, with both measurements kept in the record

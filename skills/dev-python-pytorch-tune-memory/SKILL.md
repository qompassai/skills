---
name: dev-python-pytorch-tune-memory
description: Diagnose and cure PyTorch GPU memory problems in order — allocator fragmentation first, then the real consumers — with each fix measured. Use for OOMs, creeping memory, and fit problems in estate training/inference on primo.
compatibility: >
  Requires PyTorch with CUDA on a named GPU, measured on the real job with the profiler or torch.cuda.memory_summary(). Written for primo: state the card for every number (the 46 GiB A6000 or the 8 GB 4070), select devices by name or UUID, and check nvidia-smi attribution before tuning — the other tenant's footprint is not yours to cure.
metadata:
  domain: software-development
  language: python
---

<!-- Provenance: adapted from NVIDIA skill `nemo-mbridge-perf-memory-tuning` (github.com/NVIDIA/skills @ 1c25de31e8c7b7beadace9a26f6d733c0cb90b43); per-skill licence not visible in the portion reviewed — repo-level Apache-2.0 (code) / CC-BY-4.0 (docs) applies. Method re-authored framework-agnostically. -->

# PyTorch memory tuning

## First move (free, do it before anything else)

`PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True` — a large share of OOMs are allocator fragmentation (reserved ≫ allocated), and this cures them at zero cost. Check the fragmentation signature first: if `memory_reserved` greatly exceeds `memory_allocated` at OOM, it was never a capacity problem.

## Then account, in order of size

1. Parameters (+ their dtype copies — a master-weights copy in mixed precision is a second model).
2. Optimizer state (Adam keeps two moments: 2× parameters in fp32 is the usual surprise).
3. Gradients.
4. Activations (batch × sequence × layers — the term that scales with the knobs people actually turn).
5. Workspace/fragmentation (cuBLAS workspaces, caching-allocator retention).

Use the profiler's memory timeline or `torch.cuda.memory_summary()` on the real job; do not tune against arithmetic alone — the arithmetic is how you check the measurement, not replace it.

## Cures, cheapest first

Allocator config → dtype discipline → activation checkpointing (trades compute) → batch/sequence reshape → CPU offloading (see `pytorch-cpu-offloading`) → parallelism/layout change. One cure at a time, measured (the tuning skeleton: freeze contract, one variable, ≥50-step validation), with freed GB and step-time cost both recorded.

## Primo notes

State the card for every number (A6000 vs 8 GB 4070). Watch for the other tenant: on shared primo, "memory grew" is sometimes another lane's job — check `nvidia-smi` attribution before tuning your own job for someone else's footprint.

## Guardrails

- Preconditions: a real PyTorch job with an observed memory problem (OOM, creeping memory, a fit problem), measured on that job — not arithmetic alone
- Forbidden: tuning against another tenant's footprint on shared primo; changing two cures at once; reporting freed memory without its step-time cost; treating a capacity cure as the answer to a fragmentation signature
- Stop conditions: the measurement shows the growth is another job's footprint, or a cure's step-time cost exceeds the memory it frees — stop, record both numbers, and keep the cheaper state
- Owner-escalation acts: moving the job to a different GPU class or changing its batch/sequence contract estate-wide — a capacity decision surfaced to the Owner, not a tuning step

## Outputs

- Artefacts: the memory account (parameters, optimizer state, gradients, activations, workspace — in order of size) and the cure record: one cure at a time, with freed GB and step-time cost
- Homes: the job's own tree and tuning record
- Formats: each fix measured on the real job over at least 50 steps under the frozen tuning contract (one variable per change), the card named for every number
- Verification: the profiler timeline or torch.cuda.memory_summary() agrees with the account, and the kept cure reproduces its freed-GB figure on re-measurement
- Failure output: the losing cure reported as the result — reverted, with both measurements kept in the record

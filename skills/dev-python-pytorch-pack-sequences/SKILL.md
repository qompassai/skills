---
name: dev-python-pytorch-pack-sequences
description: Pack multiple short sequences into single training examples to remove padding waste — with correct attention separation (position ids / attention boundaries), a measured padding-waste baseline, and a correctness check that packing did not change the model's answers. Use for LLM/VLM fine-tuning where sequences vary widely in length.
compatibility: >
  Requires a PyTorch LLM/VLM fine-tuning stack whose attention path supports correct packing separation (position-id reset and block-diagonal attention, or the FlashAttention varlen path), plus a fixed comparison batch. Correctness is verified in fp32 against the unpacked baseline before any performance claim.
metadata:
  domain: software-development
  language: python
---

<!-- Provenance: adapted from NVIDIA skill `nemo-mbridge-perf-sequence-packing` (github.com/NVIDIA/skills @ 1c25de31e8c7b7beadace9a26f6d733c0cb90b43); per-skill licence not visible in the portion reviewed — repo-level Apache-2.0 (code) / CC-BY-4.0 (docs) applies. Method re-authored framework-agnostically. -->

# Sequence packing

## Why, measured first

Padding waste is computable before any work: histogram the dataset's sequence lengths against the training length and compute the pad fraction. If waste is small (<~10%), packing's complexity isn't buying anything — record that and stop.

## Correctness is the whole game

Naive packing concatenates sequences and lets attention bleed across boundaries — the model trains on cross-document attention that will never occur at inference. Correct packing requires:

- Attention separation between packed sequences (block-diagonal attention via position_ids reset and, where the framework supports it, proper attention masking / FlashAttention varlen path).
- Loss masking that matches the unpacked baseline exactly (labels shifted per sequence, never across a boundary).
- Position ids restarting per sequence where the model uses them.

## Verification (before any perf claim)

1. Take a fixed batch; run it unpacked (padded) and packed; compare per-token losses on the shared sequences. They must match within an explicit numerical tolerance: in fp32 (this skill's default precision), per-token losses must agree to atol 1e-6 and rtol 1e-4 — i.e. `|packed − unpacked| ≤ 1e-6 + 1e-4 × |unpacked|` for every compared token. Any mismatch beyond that tolerance is a packing bug — find it before proceeding.
2. Only then measure throughput: tokens-per-second (real tokens, not padded tokens) before and after, under the tuning skeleton (one variable, ≥50 steps).

## Rules

- Packing changes the effective batch composition; keep the optimiser's token budget per step comparable to the baseline, or state the difference as part of the change.
- Record the packer's bin strategy (first-fit, sorted, etc.) and the length histogram it was tuned on; a packer tuned on one dataset's histogram can be a pessimisation on another's.

## Outputs

- Artefacts: the packing configuration (attention separation, loss masking, position-id handling) and the measured padding-waste and correctness record
- Homes: the training job's own tree and tuning record
- Formats: padding waste computed from the dataset's length histogram before any work; packing only through the framework's separation path (position-id reset, block-diagonal attention or FlashAttention varlen)
- Verification: a fixed batch run unpacked and packed with per-token losses matching within the stated fp32 tolerance (atol 1e-6, rtol 1e-4) before any performance claim, then throughput measured on the packed form
- Failure output: a correctness mismatch reported as the result — packing does not land, however large the throughput gain

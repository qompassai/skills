---
name: dev-python-pytorch-optimize-moe
description: The general tuning workflow for PyTorch performance work (MoE or otherwise) — freeze the contract, change one variable at a time, validate each change over at least 50 steps, and keep a tuning ledger. Use as the skeleton for any structured performance investigation; the MoE-specific checks ride inside it.
compatibility: >
  Requires a PyTorch workload (MoE or otherwise) with a freezable contract — fixed data, batch and sequence — a correctness check that must keep passing, and a step-time or throughput metric measured over at least 50 representative steps. GPU work follows primo device selection by name or UUID, never by nvidia-smi index.
metadata:
  domain: research-and-evaluation
  language: python
---

<!-- Provenance: adapted from NVIDIA skill `nemo-mbridge-perf-moe-optimization-workflow` (github.com/NVIDIA/skills @ 1c25de31e8c7b7beadace9a26f6d733c0cb90b43); per-skill licence not visible in the portion reviewed — repo-level Apache-2.0 (code) / CC-BY-4.0 (docs) applies. The workflow skeleton is generalised from the source's MoE-specific procedure; MoE checks retained as the worked example. -->

# The tuning skeleton

## 1. Freeze the contract

Before touching anything: the workload (data, batch, sequence), the correctness check that must keep passing, the metric (step time / tokens-per-second / latency percentile), and the measurement method. Performance work without a frozen contract produces numbers that cannot be compared across changes.

## 2. Baseline, honestly

Measure the untouched system with the contract's method, more than once, and record spread. Every later claim is a delta against this baseline.

## 3. One variable per change

Change a single knob; predict the direction and rough size of the effect in the ledger *before* measuring (a prediction makes a surprising result visible; without one, every result looks plausible). Measure, keep or revert, record. Interactions are investigated only after both singles are known.

## 4. Validate at ≥50 steps

Short runs lie: warmup, allocator growth, cache effects, and graph capture all settle late. A change is validated over at least 50 representative steps (or the workload's equivalent steady-state window), with the correctness check re-run at the end — a faster wrong answer is a regression with good timing.

## 5. The ledger

Step, variable, prediction, result (with spread), decision. The ledger is the deliverable; the final configuration is just its last line.

## MoE worked example (from the source)

For mixture-of-experts workloads the variable order is typically: dispatcher/all-to-all choice → expert parallelism layout → token-drop policy and capacity factor → communication/computation overlap → per-expert kernel fusion. On single-node primo most multi-node MoE machinery does not apply — the skeleton does; the example's distributed steps are noted as such, not cargo-culted onto one box.

## Guardrails

- Preconditions: a frozen contract before anything is touched: workload (data, batch, sequence), the correctness check, the metric, and the measurement method; and an honest baseline measured more than once with its spread
- Forbidden: changing two knobs at once before both singles are known; validating on a short run; keeping a change whose correctness check fails because its timing improved; reporting a number with no baseline delta
- Stop conditions: a change cannot be validated over at least 50 representative steps, or its effect cannot be separated from noise — it does not land
- Owner-escalation acts: changing the contract itself (workload, metric or correctness bar) mid-investigation — a re-freeze surfaced to the Owner, never a silent edit

## Outputs

- Artefacts: the tuning ledger: one entry per change (knob, prediction made before measuring, measured delta against the baseline, keep-or-revert), and the kept configuration
- Homes: the workload's own tree and tuning record
- Formats: one variable per change, validated at 50 or more steps with the correctness check re-run at the end of each validation
- Verification: every kept change carries its ledger entry and its validation run; the final configuration reproduces the claimed metric under the frozen contract's method
- Failure output: the reverted change and its measured result, kept in the ledger — a faster wrong answer is recorded as a regression, not a win

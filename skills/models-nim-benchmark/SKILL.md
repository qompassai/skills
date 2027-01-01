---
name: models-nim-benchmark
description: Plan and run a benchmark of a project-served model (Clef, rose, llama-class servers) under an approval-gated plan, reporting results as ranges with uncertainty — never point numbers. Use before any serving performance claim, comparison, or capacity decision.
compatibility: Requires an project-served model on primo (Clef, rose, or a llama-class server) and a written, approved benchmark plan before anything runs; the card under test and the device-order rule in force are named in the plan and in every result file.
metadata:
  domain: research-and-evaluation
---

<!-- Provenance: adapted from NVIDIA skill `nim-benchmark` (github.com/NVIDIA/skills @ 1c25de31e8c7b7beadace9a26f6d733c0cb90b43); per-skill licence not visible in the portion reviewed — repo-level Apache-2.0 (code) / CC-BY-4.0 (docs) applies. Method re-authored for project serving stacks; NIM itself is not adopted. -->

# Serving benchmark: plan, approve, measure, report ranges

## 1. Plan (written, approved before anything runs)

The plan names: the exact server build/config under test; the workload (request mix, prompt/output length distributions, concurrency ladder); the metrics (TTFT, inter-token latency, throughput, error rate) and how each is computed; warm-up and measurement windows; the hardware and its current state (which card, what else is running — on the workstation, broker contention is part of the environment and is recorded, not hidden). No benchmark runs before the plan is approved by the task owner.

## 2. Measure

- One configuration per run; a run that changes two things measures neither.
- Repeat each cell enough times to state spread; discard warm-up by the plan's rule, not by eye.
- Record raw traces, not just summaries — summaries cannot be re-cut later.

## 3. Report

Results are ranges (median with a 95% interval or min–max across repeats), never a single best number. Every comparison states both configurations in full and the environment delta between runs. A result without its plan and raw traces attached is an anecdote and is labelled as one.

## The workstation notes

Pin and name the card (A6000 vs 4070 Laptop differ by ~6× memory); state the device-order rule in force for the run (torch default vs `CUDA_DEVICE_ORDER=PCI_BUS_ID`) since it decides which physical card a "cuda:0" result describes.

## Guardrails

- Preconditions: the benchmark plan is written and approved by the task owner, naming the exact server build/config, the workload, the metrics and how each is computed, and the hardware state — nothing runs before that approval.
- Forbidden: reporting a point number where the repeats support a range; changing two variables in one run and attributing the result to either; discarding warm-up or repeats by eye instead of by the plan's rule; hiding co-tenancy — on primo, broker contention is recorded as part of the environment.
- Stop conditions: raw traces were not recorded for a cell — that cell is an anecdote and is labelled as one, never entered as a measurement.
- user-escalation: the plan's approval is the task owner's act before the run; a serving or capacity decision taken on the results is likewise the commissioning task's ruling, not this skill's.

## Outputs

- Artefacts: the benchmark results — per configuration, TTFT, inter-token latency, throughput, and error rate as ranges (median with a 95% interval or min–max across repeats), the full configuration and environment statement for both sides of any comparison, and the raw traces the summaries were cut from.
- Homes: the task record, with the approved plan — a result without its plan and raw traces attached is labelled an anecdote wherever it is cited.
- Formats: ranges with uncertainty, never point numbers; comparisons state both configurations in full and the environment delta between runs.
- Verification: every summary figure re-derives from the attached raw traces under the plan's stated computation for that metric.
- Failure output: the named unmeasured or anecdotal cell with the reason (no traces, no approval, a changed-second-variable) — never a best-run number presented as the result.
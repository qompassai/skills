---
name: models-eval-run-babysat
description: Run a long evaluation as a babysat job — launched under a record, watched on a cadence with explicit health checks, and harvested into a complete results record — rather than fired and forgotten. Use for project evals expected to run longer than ~15 minutes.
metadata:
  domain: research-and-evaluation
---

<!-- Provenance: adapted from NVIDIA skill `nemo-gym-run-and-babysit-eval` (github.com/NVIDIA/skills @ 1c25de31e8c7b7beadace9a26f6d733c0cb90b43); per-skill licence not visible in the portion reviewed — repo-level Apache-2.0 (code) / CC-BY-4.0 (docs) applies. Method re-authored for local project execution. Deliberately NOT carried over from the source: its Slurm submission machinery, its `curl … | sh` uv bootstrap, and its credential forwarding via environment passthrough — credentials on the workstation live in the pass store and are never forwarded into job environments by default. -->

# Babysat eval runs

## Launch (under the launch gate)

The run starts only with a record: eval set frozen and hashed, model/config pinned, expected duration and first-progress deadline stated, log and results paths fixed.

## Babysit cadence

Check on a stated cadence (not continuously, not never): process alive; progress counter advancing (tasks completed vs total); error rate within the expected band; resource use sane (GPU memory, disk for traces). Each check is one line in the record: time, progress, verdict (healthy / degraded / dead). Two consecutive degraded checks or one dead check triggers the failure classification (infra vs program) before any restart decision.

## Harvest

At completion — success or failure — harvest everything into the results record: full per-task outputs, the babysit log, environment state, and the analysis (see models-eval-analyse-results). A run whose outputs live only in a temp directory that a later cleanup removes is a run that didn't happen. Partial results from a failed run are harvested too and labelled partial; they are evidence, not waste.

## Rules

- Never resubmit a failed eval unchanged and call it a retry strategy; the record states what changed and why.
- Cancellation uses the runner's exact-handle cancel, never pattern kills.

## Outputs

- Artefacts: the complete results record — full per-task outputs, the babysit log (one line per check: time, progress, verdict), the environment state, the failure classification (infra vs program) where the run degraded or died, and the analysis handed to models-eval-analyse-results.
- Homes: the log and results paths fixed in the launch record before the run starts — never a temp directory a later cleanup can remove; partial results from a failed run are harvested to the same home and labelled partial.
- Formats: per-task outputs in the eval runner's own form; the babysit log as fixed-form lines in the run record.
- Verification: the harvest is checked against the launch record — every expected output class is present or named missing, and the progress totals in the babysit log reconcile with the harvested per-task outputs.
- Failure output: the harvested partial record with the failure classification and the exact point the run stopped — never a silent disappearance or an unchanged resubmission called a retry.
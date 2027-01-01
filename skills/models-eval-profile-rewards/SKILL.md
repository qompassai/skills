---
name: models-eval-profile-rewards
description: Profile per-task rewards/scores across an eval or RL task suite to choose what to train on — find saturated, impossible, noisy, and informative tasks before spending training compute. Use when selecting or pruning tasks for fine-tuning, RL, or a benchmark suite.
metadata:
  domain: research-and-evaluation
---

<!-- Provenance: adapted from NVIDIA skill `nemo-gym-reward-profiling` (github.com/NVIDIA/skills @ 1c25de31e8c7b7beadace9a26f6d733c0cb90b43); per-skill licence not visible in the portion reviewed — repo-level Apache-2.0 (code) / CC-BY-4.0 (docs) applies. Method re-authored tool-agnostically. -->

# Reward profiling for task selection

Run the current model across the whole candidate task suite first (evaluation cost), then choose the training set from the profile (training is the expensive part — choose with data).

## The four buckets

- **Saturated** (pass rate ≈ 100%): no training signal; keep a few as regression guards, drop the rest from training.
- **Impossible** (pass rate ≈ 0% across repeated attempts): no gradient either — the model can't reach the reward. Inspect a few by hand: some are broken tasks (bad checker, ambiguous spec), which is a suite bug to fix, not a model gap.
- **Noisy** (high variance across identical repeats): the reward is measuring luck or harness flake. Fix the checker/harness or drop; training on noise teaches noise.
- **Informative** (pass rate in the middle band, low repeat variance): this is the training set. Weight by how representative the task is of the target capability, not just by difficulty.

## Rules

- Profile with enough repeats per task to separate "impossible" from "unlucky" — state the repeat count and the confidence it buys.
- The profile is a file in the task record (per-task rates, bucket, decision). Re-profile after each training round; buckets move.
- Dropping tasks is a recorded decision with the profile as evidence — never a quiet edit to the suite, which would make before/after scores incomparable.

## Outputs

- Artefacts: the reward profile — per-task pass rates with the repeat count and the confidence it buys, each task's bucket (saturated, impossible, noisy, informative), and the training-set decision per task (keep as guard, drop from training, fix the checker/harness, train) — plus the list of broken tasks found (bad checker, ambiguous spec) as suite bugs.
- Homes: the profile is a file in the task record; re-profiles after each training round are new files beside it, so bucket movement is visible.
- Formats: the per-task profile table in the record's structured form; dropped tasks are recorded decisions with the profile as evidence.
- Verification: the bucket boundaries are applied mechanically to the measured rates and repeat variances — a task's bucket can be re-derived from its row.
- Failure output: the named un-profilable leg (too few repeats to separate impossible from unlucky, a checker that cannot be run) — never a bucket assigned on a single attempt.
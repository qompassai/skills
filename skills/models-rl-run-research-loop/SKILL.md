---
name: models-rl-run-research-loop
description: Run an autonomous research loop (hypothesis, experiment, measure, keep-or-revert) under hard bounds — fixed budget, frozen evaluation, one change per iteration, and a complete iteration ledger. Use for self-directed tuning or architecture exploration in project training/eval work.
metadata:
  domain: research-and-evaluation
---

<!-- Provenance: adapted from NVIDIA skill `nemo-rl-auto-research` (github.com/NVIDIA/skills @ 1c25de31e8c7b7beadace9a26f6d733c0cb90b43); per-skill licence not visible in the portion reviewed — repo-level Apache-2.0 (code) / CC-BY-4.0 (docs) applies. Loop discipline re-authored with project bounds. -->

# Bounded auto-research

An autonomous loop without bounds is a budget fire with good PR. The bounds are the skill:

## Fixed before the loop starts

- **Budget**: iterations, wall-clock, and GPU-hours — whichever hits first stops the loop.
- **Frozen evaluation**: the metric and eval set the loop optimises, hashed and unchangeable by the loop. A loop that can edit its own eval will, eventually, edit its own eval.
- **Search space**: the named variables and their ranges. Anything outside is a new commission, not an iteration.
- **Keep rule**: the statistical bar a change must clear to be kept (e.g. the two-standard-error rule in models-benchmark-gate-accuracy), stated before iteration 1.

## Iteration discipline

One change per iteration, hypothesised in the ledger before it runs ("raising X should improve Y because Z"). Measure, apply the keep rule mechanically, revert if it fails. The ledger is append-only: hypothesis, change, result, decision, for every iteration including the embarrassing ones — a ledger that only shows wins is marketing.

## Stop and report

At budget end or when the keep rule rejects N consecutive iterations (N fixed in advance): stop, and report the best configuration, its measured margin over the starting point with uncertainty, the full ledger path, and the failure classes encountered. The loop never extends its own budget, widens its own search space, or promotes its result past the normal gates — landing still goes through human review and the project's per-push discipline.

## Guardrails

- Preconditions: budget (iterations, wall-clock, GPU-hours), the frozen hashed evaluation, the named search space, and the keep rule are all fixed in the ledger before iteration 1.
- Forbidden: the loop editing its own evaluation, extending its own budget, or widening its own search space — anything outside the named space is a new commission, not an iteration; more than one change per iteration; a ledger that shows only wins — every iteration is recorded, including the embarrassing ones; promoting a result past the normal gates on the loop's own say-so.
- Stop conditions: any budget bound hits first, or the keep rule rejects the pre-fixed number of consecutive iterations — the loop stops and reports; it never argues for one more iteration.
- user-escalation: landing the loop's best configuration goes through human review and the project's per-push discipline; a new commission for anything outside the search space is the user's act.

## Outputs

- Artefacts: the iteration ledger (hypothesis, change, result, decision for every iteration, append-only), the best configuration found with its measured margin over the starting point and its uncertainty, and the closing report naming the failure classes encountered and the full ledger path.
- Homes: the ledger lives in the task record named before the loop starts; the best configuration is handed to human review through the normal gates, not landed by the loop.
- Formats: ledger entries in the loop's fixed form, one per iteration; the margin reported as a measurement with uncertainty, never a bare improvement claim.
- Verification: the keep rule is applied mechanically from the ledger — every kept change's recorded result clears the pre-registered bar, and every rejected change is reverted and shows as reverted.
- Failure output: the closing report at budget end or at the consecutive-rejection stop, with the ledger complete — never a silent extension or a wins-only summary.
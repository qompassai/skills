---
name: models-benchmark-gate-accuracy
description: Gate a model or serving change on accuracy with a statistical no-regression rule — a change passes only if the measured drop is within two standard errors of the baseline on a frozen eval set. Use when quantising, swapping, or re-serving a model whose quality must not silently regress.
metadata:
  domain: research-and-evaluation
---

<!-- Provenance: adapted from NVIDIA skill `edge-llm-benchmark-accuracy` (github.com/NVIDIA/skills @ 1c25de31e8c7b7beadace9a26f6d733c0cb90b43); per-skill licence not visible in the portion reviewed — repo-level Apache-2.0 (code) / CC-BY-4.0 (docs) applies. Method re-authored for project eval sets. -->

# Accuracy gating: the two-standard-error rule

## Setup

- Freeze the eval set before the change exists: fixed prompts/inputs, fixed scoring, held out from any tuning. Changing the eval set mid-comparison voids the comparison.
- Run the baseline on the frozen set and record per-item scores, not just the mean — the per-item record is what makes the statistics below possible.

## The rule

For the candidate: compute the mean score and the standard error of the baseline-vs-candidate difference (paired per item where the set allows pairing — it usually does, and pairing is far more sensitive than two independent means).

- **Pass**: the candidate's mean drop is smaller than two standard errors of the difference (i.e. indistinguishable from noise at roughly the 95% level), AND no pre-named guard slice (a task family, a language, a difficulty band) regresses beyond its own threshold.
- **Fail**: a drop at or beyond two standard errors, or a guard-slice breach. Near-threshold results get a rerun with more items before a decision — never a quieter threshold.
- Report effect size with the verdict: "−0.4 pp ± 0.9 pp (SE), pass" is a result; "about the same" is not.

## Project notes

- This gate complements, never replaces, the user's eye/ear verdicts where the output is perceptual: a statistically clean audio or image change can still fail the user, and that failure governs.
- Pairs naturally with the quantisation trials (e.g. W4A8 vs FP8): the frozen set and the paired-difference rule are what turn "looks fine" into a number a ruling can rest on.

## Guardrails

- Preconditions: the eval set is frozen and hashed before the candidate exists, the baseline's per-item scores are recorded, and any guard slices are named in advance.
- Forbidden: changing the eval set mid-comparison; deciding on means alone where per-item pairing is available; loosening the two-standard-error threshold or a guard-slice threshold to pass a near-threshold candidate — it gets more items, never a quieter threshold.
- Stop conditions: the candidate's drop reaches two standard errors, or a guard slice breaches its threshold — the change does not ship and the measured drop is the report.
- user-escalation: where the output is perceptual, the user's eye/ear verdict governs over a statistically clean result — a perceptual failure is surfaced, never argued away with the gate's numbers.

## Outputs

- Artefacts: the gate verdict for the change — pass or fail — with the measured effect size and its standard error (e.g. −0.4 pp ± 0.9 pp (SE)), the per-item score record for baseline and candidate, and each guard slice's result against its own threshold.
- Homes: the trial or intake record that commissioned the gate; the frozen eval set and its per-item records stay with that record.
- Formats: the verdict as a number-bearing line, never a qualitative summary — "about the same" is not an output of this gate.
- Verification: the comparison is reproducible from the frozen set and the per-item records — paired differences recomputed from them give the reported mean and standard error.
- Failure output: the fail verdict with the measured drop and the breached slice named — never a quieter threshold or a rerun-until-pass.
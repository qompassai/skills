---
name: tao-recipe-validate-transfer
description: Validate that a training recipe, config, or tuned setup transferred from one model, dataset, or machine still means what it meant at the source — reproduce the source checkpoint's behaviour first, check split leakage by perceptual hash, and report the domain gap before training anything. Use whenever a recipe is ported across models, datasets, or hardware in project training work.
metadata:
  domain: research-and-evaluation
---

<!-- Provenance: adapted from NVIDIA skill `tao-validate-recipe-transfer` (github.com/NVIDIA/skills @ 1c25de31e8c7b7beadace9a26f6d733c0cb90b43); per-skill licence not visible in the portion reviewed — repo-level Apache-2.0 (code) / CC-BY-4.0 (docs) applies. Method re-authored; no TAO code or containers. -->

# Recipe transfer validation

A transferred recipe fails silently in three places: the checkpoint doesn't behave as it did at the source, the data splits leak, and the new domain differs from the old in ways the recipe assumed away. Gate all three, in this order, before any training run.

## Phase A — reproduction gate

Run the *source* recipe against the *source* checkpoint on a fixed probe set in the new environment. Compare against the source environment's recorded outputs (metrics or raw predictions). Divergence here is an environment/porting defect, not a training result — stop and fix it before proceeding. No Phase A pass, no transfer claim.

## Leakage check

Perceptual-hash the train and eval splits (and any fine-tune set) and intersect the hash sets, including near-duplicate thresholds stated in advance. Exact-hash-only checks miss resized/recompressed copies, which are the usual leak. Any intersection is reported with counts and examples; "we split randomly" is not a leakage check.

## Domain-gap report

Diff source vs target on the axes the recipe depends on: input statistics, label distribution, sequence/image geometry, class balance. Bucket every recipe field into: carried unchanged (and why that's safe), adapted (old → new, with reason), or dropped. The report is a file in the task record.

## Verification ladder

Reproduction (Phase A) → small-budget run on target data → full run. Each rung's evidence is recorded before the next is authorised; skipping rungs is a decision the record names, not a default.

## Guardrails

- Preconditions: the source recipe, the source checkpoint, and the source environment's recorded outputs on the fixed probe set are all in hand before Phase A runs.
- Forbidden: a transfer claim without a Phase A pass; exact-hash-only leakage checks (near-duplicate thresholds are stated in advance and perceptual hashing is used); skipping a verification-ladder rung without the record naming that decision.
- Stop conditions: Phase A diverges — that is an environment or porting defect, and work stops to fix it before any training; any train/eval hash intersection is found — it is reported with counts and examples before anything proceeds.
- user-escalation: authorising the full run at the top of the ladder, and accepting a domain gap the report names as material, are the user's decisions on the recorded evidence.

## Outputs

- Artefacts: the Phase A reproduction result against the source environment's recorded outputs, the leakage report (hash-set intersections with counts and examples, near-duplicate thresholds stated), and the domain-gap report — every recipe field bucketed carried unchanged, adapted (old to new, with reason), or dropped.
- Homes: the domain-gap report is a file in the task record; the other two reports land beside it.
- Formats: the three reports are the contract — a transfer proceeds up the verification ladder (reproduction, small-budget run, full run) only on their recorded evidence.
- Verification: each ladder rung's evidence is recorded before the next is authorised; the leakage check is perceptual-hash based, including near-duplicates, never exact-hash only.
- Failure output: the divergence, intersection, or gap named with its numbers — never a transfer reported validated on a skipped rung.

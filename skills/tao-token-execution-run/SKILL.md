---
name: tao-token-execution-run
description: Run a long multi-stage agent task cheaply without losing the thread — compile the task into stage cards, run stages in fresh small sessions, keep all state on disk, drive stages with a deterministic script, and never auto-retry. Use for long pass work, batch processing, and any task whose context would otherwise grow unbounded.
metadata:
  domain: infrastructure
  content_label: privileged-ops
---

<!-- Provenance: adapted from NVIDIA skill `tao-token-efficient-execution` (github.com/NVIDIA/skills @ 1c25de31e8c7b7beadace9a26f6d733c0cb90b43); per-skill licence not visible in the portion reviewed — repo-level Apache-2.0 (code) / CC-BY-4.0 (docs) applies. Method re-authored for project pass work. The source skill's bundled install.sh is not carried over. -->

# Token-efficient execution

Context is the budget. Structure the work so no session needs to hold all of it.

## Stage cards

Compile the task into stage cards before starting: each card names its inputs (files, not memories), its single job, its outputs (files), and its done-condition. A stage card must be executable by a fresh session that has read nothing else. If a card can't be written that way, the stage boundary is in the wrong place.

## Fresh small sessions, state on disk

Run each stage in a fresh session whose context is the card plus its input files. Everything a later stage needs is written to disk by the stage that produced it — state carried "in the conversation" is state that will be lost, compacted, or misremembered. The disk state is the single source of truth; sessions are disposable.

## Deterministic driver, no auto-retry

A small script (not an agent) sequences the stages: it checks done-conditions, launches the next stage, and stops on failure. Failures are surfaced, never auto-retried — an automatic retry loop converts a diagnosable failure into spent budget and a misleading success. A human or a supervising agent decides whether a failed stage re-runs, and that decision is recorded.

## Project notes

This is the shape the project's pass system already approximates (briefs, sealed records, handoffs); the draft's contribution is the discipline of card-first compilation and the no-auto-retry rule stated as law. Claimed savings in the source material (74–91% token reduction) are the vendor's numbers for their workloads — treat as a hypothesis to measure on one project task before citing.

## Guardrails

- Preconditions: the task is compiled into stage cards before any stage starts, and every card names file inputs, one job, file outputs, and a done-condition a fresh session can execute with nothing else read.
- Forbidden: carrying state in the conversation instead of on disk; auto-retry in the driver — a failed stage is surfaced, never re-run by the sequencer; presenting a retried success as equivalent to a clean pass.
- Stop conditions: a stage fails its done-condition, or a card cannot be made self-contained — the run stops there; a card that cannot stand alone means the stage boundary moves, not that the card ships with a hidden dependency.
- user-escalation: whether a failed stage re-runs is decided by a human or a supervising agent, and that decision is recorded; claimed token savings from the source material are a hypothesis to measure on one project task before being cited.

## Outputs

- Artefacts: the stage cards (file inputs, one job, file outputs, done-condition per card) and the on-disk state each stage writes for the next — the disk state is the single source of truth.
- Homes: cards and stage state live in the task's own working tree, named by the cards themselves; nothing a later stage needs lives only in a conversation.
- Formats: the cards are the plan of record; the deterministic driver script sequences them and checks done-conditions mechanically.
- Verification: each stage's done-condition is checked by the driver before the next stage launches, and a stage is complete only when its named output files exist and satisfy the card.
- Failure output: the failed stage surfaced with its failure — never an auto-retry, and never a success reported for a stage whose done-condition was not met.

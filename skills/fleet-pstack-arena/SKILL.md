---
name: fleet-pstack-arena
description: "Spawn N candidate lanes at the same non-trivial task, cross-judge them with an other-vendor seat, pick a base, and graft the strongest parts of the losers into it. Use when asked to arena a task, or when one attempt would lock in the wrong shape. Not for partitioned coverage of independent slices; that is fleet-pstack-swarm. Not for adversarial defect-hunting; that is fleet-pstack-interrogate."
license: MIT
compatibility: Requires at least two seatable candidate lanes and an other-vendor judge seat (Astra 6.3) for the cross-judge phase.
allowed-tools: Read Grep Glob Bash Write
metadata:
  origin_lane: grill-s0-adapt
  content_label: sfw
---

# Arena

Competing attempts, one synthesized artefact. Six phases; open a
task list with one entry per phase before launching anything.

## Phase A: Frame

Every candidate gets the same prompt, so the prompt is the contract.

1. State the artefact each candidate is producing.
2. Derive the rubric: 3–6 concrete, gradeable criteria for success on
   this task. It is the picker's tool in Phase D. Candidates see only
   the task.
3. Pick the runners from the `arena runners` line of the fleet
   mapping: by default a Claude lane (worker profile, default
   family), a second Claude lane (orchestrator profile, exception
   family — the two Claude seats are distinguished by family,
   which is the panel's family-diversity claim), and an Astra 6.3
   seat as the second vendor. Spawn more for multiple design
   directions; repeat a seat when the work is generation-bound,
   not judgment-sensitive.
4. Give each candidate its own output location (a worktree where
   possible, otherwise a named scratch dir), so shared state is
   separated before anything is serialized.

## Phase B: Fan out

Seat all N candidates, each with the task, the path to the shared
grounding, its own output path, and instructions to produce the
artefact plus a short rationale naming the alternatives it
considered and what it rejected. On the pax-dispatch route the
candidates run sequentially — pax-dispatch serializes workers
under one focus — each with its own isolated output; that
serialization is the current degradation on that route, stated,
not smoothed into a parallel claim. A dropout proceeds with N-1
and is noted.

## Phase C: Cross-judge

Spawn one read-only judge from the `arena cross-judge pool` line of
the fleet mapping, under vendor exclusion: the judge is never the
parent's vendor — a Claude parent is judged by the Astra seat
only, an Astra parent by a Claude seat only. While you read in
Phase D, the judge scores each candidate, by path label, on each
rubric criterion and recommends a base. If no eligible
other-vendor seat is available, skip the judge and disclose the
skip in the synthesis note — never seat a same-vendor fallback.

## Phase D: Pick a base

Read every candidate end to end before picking. Score each against
the rubric criterion by criterion, not on holistic feel, and compare
with the cross-judge when Phase C ran one. Agreement confirms the
pick; disagreement means one side is biased or the rubric was
ambiguous — read both rationales before deciding. Pick the base a
future maintainer can extend most easily without breaking invariants;
on a tie prefer the cleaner boundary or the smaller surface.

## Phase E: Graft

Walk each losing candidate once more for what is worth porting into
the base — usually one or two things per candidate, not most of it.
Fold each graft in by hand, redesigned to fit the base's one mental
model; do not paste mechanically. If the candidates converge on one
shape, that is strong agreement: note it and ship the consensus, no
graft needed. If they wildly diverge, Phase A was under-specified:
reframe and re-run rather than averaging the divergence.

## Phase F: Verify

Verify the synthesized artefact like any other output, against the
real thing. If verification finds a problem the arena missed, either
Phase A was wrong (reframe and re-run) or a candidate caught it and
the graft was missed (return to Phase E). Do not paper over it.

## Trigger-scoped loading

Loads only on an arena trigger: a named bakeoff, or a task where one
attempt would lock in the wrong shape.

## Guardrails

- Preconditions: a rubric of 3–6 gradeable criteria, at least two seatable runners, and a separate output location per candidate.
- Forbidden: the judge coming from the parent's vendor, at any position in the pool (an unavailable eligible seat means Phase C is skipped with disclosure, never a same-vendor fallback); picking a base without reading every candidate; mechanical pasting of grafts; candidates seeing the rubric.
- Stop conditions: fewer than two candidates produce output — the arena is void, report it; do not pick a sole survivor by default without naming that the arena failed.
- Owner-escalation acts: pushes, merges, deploys, deletions, messages to
  people outside the run, and any spend stay the Owner's acts or need
  the Owner's named authorization; this skill never grants them itself.

## Outputs

- Artefacts: one synthesized artefact plus a synthesis note: the base and why, the cross-judge verdict (or that Phase C was skipped), each graft with its source candidate, what was rejected and why, convergence or dropouts, and the verification result.
- Homes: the artefact's own home; candidate outputs stay in their named locations and are cited in the synthesis note.
- Verification: Phase F verification against the real artefact, reported with its evidence; an unverified synthesis is a draft and is labelled so.
- Failure output: a note naming the failed phase, the surviving candidates, and whether a reframe is needed — never a silent single-attempt fallback.

## Provenance

Adapted from Lauren Tan's pstack `arena` (pstack 0.15.51,
MIT), cursor/plugins @ 572c1166, in estate shape by lane
grill-s0-adapt; mapping echoes cured by lane grill-s0-cure. Full basis and estate changes:
`references/provenance-and-basis.md`. Where this skill and the
upstream text differ, this skill governs in the estate.

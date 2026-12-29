---
name: fleet-pstack-swarm
description: "Fan out N lanes on partitioned slices or identical race briefs, drain them, and return one consolidated report. Use when asked to swarm a task, or for parallel coverage, races, gauntlets, and exploration across independent slices. Not for a single sequential task, and not for picking and grafting competing full attempts; that is fleet-pstack-arena."
license: MIT
compatibility: Requires a dispatch route for the workers (Pax subagents on hatch or pax-dispatch on primo — the primo route serializes workers under one focus, so they run sequentially there) and a writable output location per worker.
allowed-tools: Read Grep Glob Bash Write
metadata:
  origin_lane: grill-s0-adapt
  content_label: sfw
---

# Swarm

Fan out, drain, report once. Four phases; open a task list with one
entry per phase before launching anything.

## Phase A: Frame

1. State the done predicate and the artefact or report the swarm must
   return.
2. Choose the shape: partition into slices, race N workers on
   identical briefs, or mix. For a race or mixed shape, declare
   `first pass`, `rank all`, or `best-of` before spawning.
3. Pick the worker seat from the `swarm workers` line of the fleet
   mapping (`fleet-pstack-setup/references/pstack-models-fleet.md`):
   a Claude lane stated as three attributes — worker profile
   (permissions), default family, high effort target (a target: the
   worker profile expresses no effort level, per the mapping's
   budget gap). Verification work always runs on this seat, on a
   separate brief with a separate output from the work it verifies.
   For a race or comparison, name each arm's seat up front with
   explicit per-arm overrides — permissions, family, and effort
   per arm; an arm with no override takes the `swarm workers`
   line whole.
4. Give each worker its own writable output. When workers verify or
   measure commits, each brief names the exact SHAs; a measurement
   brief also names the method (sample count, what one sample is,
   order). The worker records both in its result.

## Phase B: Fan out

Seat all N workers, each with a brief file that stands alone: goal,
scope, exact slice or race arm, how to verify, what to report. On
the pax-dispatch route the workers run sequentially — pax-dispatch
serializes workers under one focus — each with its own isolated
output; that serialization is the current degradation on that
route, stated, not smoothed into a parallel claim. Reports use
PASS, ISSUES, or BLOCKED with evidence. A worker that can prove a
defect reports ISSUES and lists every issue it can prove, not only
the first. If a worker drops out, proceed with N-1 and note it.

## Phase C: Aggregate

Read the terminal results. Drop a result that does not record the
SHAs and method its brief names, and respawn that worker once. After
a second miss, record a gap; a gap does not count as a pass. For
coverage, every required slice needs a result. For a race, apply the
selection rule declared up front. Do not paste raw worker dumps.

## Phase D: Report

Return one consolidated report: a result table, issue one-liners,
gaps or dropouts, and the race rule when used.

## Trigger-scoped loading

This skill loads only on a fan-out trigger. Its phases are not a
default shape for ordinary single-lane work.

## Guardrails

- Preconditions: a done predicate, a declared shape (and race rule where applicable), and a per-worker writable output.
- Forbidden: two workers writing the same output; counting a gap or a dropout as a pass; pasting raw worker dumps into the report; spawning workers without brief files.
- Stop conditions: fewer than two workers can be seated for a race, or the slices cannot be made independent — report the shape failure instead of serializing silently.
- Owner-escalation acts: pushes, merges, deploys, deletions, messages to
  people outside the run, and any spend stay the Owner's acts or need
  the Owner's named authorization; this skill never grants them itself.

## Outputs

- Artefacts: one consolidated report: result table, issue one-liners, gaps/dropouts, race rule when used.
- Homes: the caller's record; worker outputs stay in their own named homes and are cited, not copied.
- Verification: every required slice has a terminal result or a named gap; measurement results carry their SHAs and method.
- Failure output: a report naming the unseated or dropped workers and the slices left uncovered — never a partial result presented as coverage.

## Provenance

Adapted from Lauren Tan's pstack `swarm` (pstack 0.15.51,
MIT), cursor/plugins @ 572c1166, in estate shape by lane
grill-s0-adapt; mapping echoes cured by lane grill-s0-cure. Full basis and estate changes:
`references/provenance-and-basis.md`. Where this skill and the
upstream text differ, this skill governs in the estate.

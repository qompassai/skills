---
name: game-engine-optimize-godot-performance
description: >-
  The project performance skill: profile before optimising, name the
  bottleneck class (CPU logic, physics, draw calls, memory, load
  hitches), then apply the matching cure — pooling, visibility-gated
  processing, instanced/batched rendering, staggered expensive queries,
  simplified collision, worker-thread offload, texture compression.
  Written for ~/app titles and for judging the performance of
  decompiled Godot projects under census. Use when a title drops
  frames, a budget is blown, or an optimisation is proposed. Trigger
  keywords: profiling, bottleneck, frame budget, object pooling,
  culling, draw calls, instancing, staggered updates, MultiMesh.
license: Apache-2.0
metadata:
  domain: game-development
---

# Performance — profiler first, cure by bottleneck class

## Source

Adapted in the project's own words from the
`godot-performance-optimization` skill in the the workstation Godot skills pack
(`~/.godot/skills` on the workstation, a the workstation path), reviewed in
the authoring machine `records/` (CENSUS.md, verdict
ADAPT-AS-SKILL, rank (c)3 — the review noted the collection had no
performance-profiling skill at all; this fills it). Licence: none
found anywhere in the source pack; treated as most permissive under
the project NO-LICENCE standard; the terms
ledger records "licence: none found". No source prose or code copied.

## Purpose

Optimisation without a measured bottleneck is guesswork that usually
makes the wrong thing faster. This skill fixes the order of work and
the cure catalogue, in engine-neutral terms with Godot readings where
a studied project is being judged.

## The order of work

1. **State the budget.** Frame time at the target rate, memory ceiling,
   load-hitch tolerance — numbers, before any measurement.
2. **Profile the real scene.** Use its profiler/monitors on
   the workload that actually drops frames, not a synthetic best case.
   Record which class dominates: logic, physics, rendering, memory
   pressure, or loading.
3. **Name one bottleneck and its evidence.** "Physics broadphase,
   6 ms of a 16.6 ms frame, profiler capture attached" — not "physics
   feels slow".
4. **Apply the matching cure below.** One cure, re-profile, compare.
5. **Bank the before/after numbers** in the task record. An
   optimisation claim without both numbers is unverified.

## Cures by class

- **Allocation churn (logic/memory):** pool anything spawned in
  bursts — projectiles, enemies, particles, popups. Acquire/release
  resets state; it never constructs or destroys in the hot path.
- **Off-screen work (logic/physics):** gate processing on visibility.
  An entity outside the view does not tick AI, animation logic, or
  queries until it returns. In Godot readings this is the
  visibility-notifier pattern; the project form is a visibility flag
  the scheduler honours.
- **Draw calls (rendering):** share materials, atlas small textures,
  and instance repeated meshes so a crowd costs a handful of draws.
  Per-instance data (colour, flash) rides instance uniforms, never
  duplicated materials (see `game-engine-author-godot-shaders`).
- **Expensive queries (physics/AI):** stagger them. Pathfinding,
  line-of-sight fans, and target searches run on a per-entity cadence
  (every N frames, offset per entity), never all on the same frame.
  Prefer direct space queries over standing query nodes when the
  count is high.
- **Collision cost (physics):** simplified primitive shapes for
  anything resolved every step; detailed shapes only where the
  silhouette is the gameplay. Never add or remove physics objects
  mid-step; defer structural changes to a safe point.
- **Main-thread stalls (loading/compute):** heavy, scene-tree-free
  work goes to a worker pool with results delivered back; the frame
  thread never blocks on file I/O, generation, or baking.
- **Memory (assets):** compressed textures sized for their on-screen
  footprint; shared resources shared deliberately, per-instance copies
  only where state differs (see
  `game-engine-read-godot-resources`).
- **Logging in hot paths:** per-frame printing is file I/O in the
  frame loop. Diagnostics are counters and sampled monitors in
  release-shaped builds.

## Anti-patterns

- Optimising before profiling, or from a profiler run on the wrong
  scene.
- Path lookups (`get_node`-style traversal) inside per-frame code —
  resolve references once at setup.
- Treating a server/direct-rendering bypass as a first resort: it is
  the last cure, after pooling, culling, and batching are measured
  insufficient, because it trades away the scene model.

## Review checklist

- [ ] Budget stated as numbers before measurement.
- [ ] Bottleneck class named with profiler evidence.
- [ ] One cure at a time; before/after numbers banked.
- [ ] Hot path free of construction, path lookups, and logging.
- [ ] Expensive queries staggered; off-screen entities idle.

## Guardrails

- Preconditions: a numeric budget is stated first (frame time at the target rate, memory ceiling, load-hitch tolerance) and the real workload that drops frames is available to profile.
- Forbidden: optimising before profiling, or naming a bottleneck without its profiler evidence; applying a cure from the wrong class; claiming an improvement without banked before and after numbers.
- Stop conditions: the profiler cannot attribute the dominant class, or a cure does not move its class's number on re-profile - the work stops at that bottleneck with the number named and the cure reverted or re-chosen.
- user-escalation acts: none by default; raising a title's budget is a title act, never a lane judgement inside an optimisation pass.

## Outputs

- Artefacts: the bottleneck finding (class, evidence, profiler capture) and the applied cure, with the before and after numbers banked in the task record.
- Homes: the finding and numbers land in the task record for the title under work; the cure lands in that title's own tree.
- Formats: one named bottleneck and one matching cure per pass, re-profiled before the next pass begins.
- Verification: re-profiling the same real workload after the cure and comparing against the stated budget.
- Failure output: the class whose number did not move named - never an optimisation claim carried on a single measurement.

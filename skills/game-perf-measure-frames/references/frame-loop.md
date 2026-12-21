# The frame loop — project reference

Distilled from the upstream `performance-optimization` material
(gamedev-skills/awesome-gamedev-agent-skills @ 47ad6542, Apache-2.0).
The upstream Unity/Unreal/Roblox profiling walkthroughs are not
carried; what follows is the transferable loop and reporting contract
in project terms.

## Capture contract

A capture artefact records: title and build hash, scene/level id,
hardware (machine named — the authoring machine vs the workstation class differences matter),
sample count after warm-up exclusion, median frame time, p95 frame
time, worst 1% cluster summary, and per-system share (render, sim,
AI, physics, UI, audio — as the title's instrumentation exposes).
Captures are kept as run artefacts; a number quoted without its
capture is an anecdote.

## Triage order

1. Largest per-system share.
2. Within it, the largest single contributor the instrumentation
   names.
3. Spikes before averages: a p95 problem is usually a periodic spike
   (allocation, repath storm, shader compile, GC-equivalent pause),
   and the spike's period is the first diagnostic.

## Reporting contract

Every performance report states: baseline capture id, after capture
id, median and p95 before/after, the delta as a ratio, the confirmed
cause (with its reproduction), the fix, and the gate state (p95 vs
recorded baseline ± tolerance). Failure classes are named in advance
where the loop is run as a gate: share-shift (a fix that moves cost
to another system), spike-move (the spike changes period instead of
dying), loaded-bench (environment, not code).

## The p95 CI gate

- The gate compares the candidate build's p95 on the reference scene
  against the title's recorded baseline p95 with the title's stated
  tolerance.
- A breach fails by number: candidate p95, baseline p95, tolerance,
  capture ids.
- Baselines are re-recorded only by a named act (a deliberate
  performance change landing), never silently by the gate run itself.

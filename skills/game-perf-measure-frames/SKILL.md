---
name: game-perf-measure-frames
license: Apache-2.0
description: Performance work for project titles as a measured loop — profile before touching code, triage by frame-time share, fix at the cause, re-measure, and report frame-time distributions (median and p95) against the title's own recorded baselines, with the p95 CI-gate shape kept. Use when a title misses its frame budget, when a regression is suspected, or when someone proposes an optimisation. Budgets come from project measurements or are labelled unmeasured; no typical-value tables are inherited. Distinct from game-engine-optimize-godot-performance, which is engine-specific Godot tuning.
metadata:
  domain: game-development
---

# Performance — the measured loop (project)

Adapted for the project from `performance-optimization` in
gamedev-skills/awesome-gamedev-agent-skills @ 47ad6542 (Apache-2.0) —
see [references/upstream-provenance.md](references/upstream-provenance.md).

Performance work is a loop, not a vibe: **measure → triage → fix at
cause → re-measure → report**. Every claim in the loop is a number
produced by a run on the title being optimised. This skill keeps the
upstream discipline's loop, triage order, reporting contract and the
p95 CI-gate shape, and replaces everything engine-specific: the
frame-stats harness is re-implemented for the project renderer, and
the budget numbers are the project's own.

**Boundary.** `game-engine-optimize-godot-performance` is
engine-specific Godot tuning knowledge. This skill is the
engine-independent measurement discipline that governs project titles
(and any title): how a frame budget is set, proven and regressed.
Where both could apply, this skill's measurement contract governs
what may be claimed; the Godot skill informs what to change inside a
Godot build.

## The loop

1. **Profile first.** Capture a frame-time distribution on the target
   hardware and scene before changing anything: median, p95, worst
   cluster, and the per-system share (render, sim, AI, physics, UI,
   audio). An optimisation proposed without this capture is a guess
   and is treated as one.
2. **Triage by share.** Work the largest share first. A 40% system
   optimised by half beats a 2% system eliminated. State the share
   arithmetic in the report.
3. **Fix at cause.** The reproduction and the confirmed cause precede
   the cure (project standing rule). "It got faster after I touched
   X" without a cause is a correlation, reported as such.
4. **Re-measure the same capture.** Same scene, same hardware, same
   build configuration except the fix. Report before/after
   distributions, not single frames.
5. **Report and gate.** The report carries baseline, after, delta,
   and the run artefacts. The CI gate compares p95 frame time against
   the title's recorded baseline with the title's tolerance; a breach
   fails the gate by number.

## Budgets — project baselines or explicit labels

- A frame budget is a number measured on project hardware for the
  title in question, recorded with its scene and build provenance.
- Upstream's "typical" budget tables (per-platform millisecond
  figures presented as norms) are **not carried**. Where no project
  measurement exists yet, the number is written as an *unmeasured
  starting point* and the first loop run replaces it.
- Targets are stated as distributions (median and p95 at a named
  scene), never as a single "runs at 60 fps" claim.

## The frame-stats harness (project renderer)

- Per-frame timings are captured from the project renderer's own
  instrumentation points (frame begin/end, per-pass timings where
  the renderer exposes them), written as a run artefact (scene,
  build hash, hardware, sample count).
- The harness is part of the title's tooling, usable by hand and by
  the gate — dual usability, like every project tool.
- Sampling discipline: warm-up excluded by count, sample size stated,
  background load on the bench machine named when it is not idle —
  a p95 measured on a loaded box is labelled as such (it has caught
  real pacing faults before, and it has also cried wolf).

## Gotchas

- **Optimising the wrong system** — the visible hitch is often a
  hitch *caused* elsewhere (a sim spike presenting as a render
  stall). The per-system share decides, not the symptom.
- **Single-frame evidence** — one fast run after the fix proves
  nothing; distributions or it did not happen.
- **The loaded-bench wolf** — a p95 breach measured while the bench
  machine ran other heavy work is an environment finding first, a
  code finding second. Re-run on a quiet box before convicting code.
- **Micro-optimising cold paths** — work the share table top-down;
  effort spent below the top three shares needs a stated reason.
- **Regression amnesia** — a fix that is not wired into the p95 gate
  will regress silently. Landing the gate is part of landing the fix.
## Guardrails

- Preconditions: a frame-time capture on the target hardware and scene exists before any code is touched - an optimisation proposed without the capture is a guess and is treated as one.
- Forbidden: inheriting upstream typical-value budget tables; claiming a budget that was not measured on project hardware for the title in question without labelling it an unmeasured starting point; reporting a single fast run as proof; convicting code on a p95 measured on a loaded bench before re-running on a quiet box.
- Stop conditions: the cause is not confirmed by reproduction, or the re-measurement cannot repeat the same capture (same scene, hardware, and build configuration) - the loop stops at that step with the gap named.
- user-escalation acts: none by default; how a stack or scene feels remains partly the user's eye, but a feel verdict never overrides a distribution.
## Outputs

- Artefacts: the performance report - baseline and after distributions (median and p95) at the named scene, the per-system share table, the delta, and the run artefacts (scene, build hash, hardware, sample count) behind every number.
- Homes: artefacts land in the title's record or tooling home the job names, beside the baseline they are compared against.
- Formats: budgets and results as distributions (median and p95 at a named scene), never a single runs-at-60-fps claim; unmeasured numbers labelled unmeasured.
- Verification: the p95 CI gate compares the after distribution against the title's recorded baseline with the title's tolerance, and landing the fix includes wiring it into that gate.
- Failure output: the gate breach or unconfirmed cause named with its numbers - never an optimisation reported as landed on correlation alone.

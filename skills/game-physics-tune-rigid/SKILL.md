---
name: game-physics-tune-rigid
license: Apache-2.0
description: Tune rigid-body physics in project titles on the fixed-step simulation — solver step rate, collision margins, friction and restitution, continuous collision for fast movers — verified by two probes re-implemented in Rust against the project sim, namely a tunnelling test and a step-rate probe. Use when bodies tunnel through geometry, jitter, stack badly, or feel wrong in ways that trace to solver parameters. Rigid bodies only — bone, spring and auxiliary-chain dynamics are a disjoint system (project_bone_dynamics and the R-6 spring work) and are never tuned here.
metadata:
  domain: game-development
---

# Physics tuning — rigid bodies (project)

Adapted for the project from `physics-tuning` in
gamedev-skills/awesome-gamedev-agent-skills @ 47ad6542 (Apache-2.0) —
see [references/upstream-provenance.md](references/upstream-provenance.md).

**Scope boundary, stated first because it is the commonest error in
this area: this skill covers rigid bodies only.** Bone dynamics,
spring chains and auxiliary-chain secondary motion are a different
system with its own home (`project_bone_dynamics`, the R-6 spring
derive-and-probe work, the bone-chain solver line). Nothing here —
no solver rate, no margin, no probe — says anything about springs,
and no spring result validates a rigid-body claim. The two systems
are disjoint; keep their tuning, evidence and verdicts separate.

## The tuning surface (fixed-step sim)

- **Step rate.** The sim steps at a fixed rate; physics parameters
  are tuned against that rate and recorded with it. Changing the
  rate re-opens every number tuned under the old one.
- **Collision margins / skin width.** The gap bodies rest at. Too
  small invites tunnelling and jitter; too large makes stacks float
  and edges catch on air.
- **Friction and restitution.** Per-material-pair values in data,
  not constants in code; combined by the pair rule the title records.
- **Continuous collision (CCD).** For bodies whose per-step travel
  exceeds their smallest dimension — the tunnel probe decides where
  it is required, not intuition.
- **Sleep thresholds.** Bodies at rest leave the solver; thresholds
  tuned so stacks settle without visible popping awake.

## The two probes (Rust, against the project fixed-step sim)

### 1. Tunnel test

Fire the title's fastest rigid bodies at its thinnest colliders
across the parameter grid (step rate × margin × CCD on/off) in the
headless sim. The probe reports, per configuration, the count of
pass-throughs over N shots. A configuration ships only with zero
pass-throughs at the title's fastest legitimate velocity — and the
velocity is measured from gameplay data, not guessed.

### 2. Step-rate probe

Run a reference scene (stack, pendulum, rolling body) at candidate
step rates and compare trajectories against the highest-rate
reference run. The probe reports divergence per rate; the title
picks the cheapest rate whose divergence stays inside its recorded
tolerance. This is how a step-rate change is justified — by the
probe's numbers, never by "it felt the same".

Probe detail is in
[references/rigid-probes.md](references/rigid-probes.md).

## Workflow

1. Reproduce the defect in the headless sim first (tunnelling,
   jitter, bad stacking) — a tuning change without a reproduction is
   superstition.
2. Identify which parameter class owns the defect (rate, margin,
   material pair, CCD, sleep) from the reproduction's shape.
3. Change one parameter class at a time; re-run both probes plus the
   reproduction.
4. Record the tuned values in the title's physics data with the step
   rate they were tuned under.

## Gotchas

- **Tuning springs with rigid tools** (or vice versa) — the boundary
  above; the systems share no parameters and no evidence.
- **Rate-blind tuning** — values tuned at one step rate silently
  change meaning at another; the step-rate probe is the only
  justification for a rate change.
- **CCD everywhere** — continuous collision costs; the tunnel test
  names the bodies that need it.
- **Margin as a jitter cure-all** — raising the skin width hides
  jitter while breaking edge behaviour; find the jitter's cause
  (usually solver order or a sleeping neighbour) first.
- **Feel as the only gate** — how a stack settles is partly the
  user's eye, but tunnelling and divergence are numbers; never let
  a feel verdict override a probe failure.
## Guardrails

- Preconditions: the defect (tunnelling, jitter, bad stacking) is reproduced in the headless sim first - a tuning change without a reproduction is superstition.
- Forbidden: tuning bone, spring, or auxiliary-chain dynamics here (a disjoint system with its own home, sharing no parameters or evidence with rigid bodies); changing more than one parameter class at a time; justifying a step-rate change by feel instead of the step-rate probe; enabling continuous collision everywhere instead of where the tunnel test names it.
- Stop conditions: a configuration shows any pass-through at the title's fastest legitimate velocity, or a candidate step rate's divergence leaves the title's recorded tolerance - that configuration stops and does not ship.
- user-escalation acts: none by default; how a stack settles is partly the user's eye, but a feel verdict never overrides a probe failure.
## Outputs

- Artefacts: the tuned physics values recorded in the title's physics data with the step rate they were tuned under, plus the two probe reports - tunnel-test pass-through counts per configuration and step-rate divergence per candidate rate.
- Homes: artefacts land in the title's physics data and record home the job names, beside the reproduction they answer.
- Formats: friction and restitution as per-material-pair data values combined by the title's recorded pair rule, never constants buried in code; velocities measured from gameplay data, not guessed.
- Verification: both probes re-run after every change, plus the original reproduction - a configuration ships only with zero pass-throughs at the fastest legitimate velocity.
- Failure output: the failing configuration named with its counts (pass-throughs, divergence) - never tuned values recorded without the step rate they belong to.

# Rigid-body probes — project reference

Distilled from the upstream `physics-tuning` material
(gamedev-skills/awesome-gamedev-agent-skills @ 47ad6542, Apache-2.0)
and re-cast as Rust probes over the project fixed-step sim. Engine
panel locations and per-engine solver settings from the upstream file
are not carried.

## Tunnel test — construction

- **Shots:** the title's fastest rigid body archetypes (by measured
  gameplay velocity) fired at the thinnest collider archetypes, at
  approach angles spanning head-on to grazing.
- **Grid:** step rate × skin width × CCD on/off, N shots per cell
  (N stated in the report; 200 is a reasonable floor).
- **Verdict:** pass-through count per cell. Ship configurations are
  zero-count cells at the fastest legitimate velocity; the report
  names the velocity and its gameplay source.
- **Failure reading:** pass-throughs only with CCD off → CCD required
  for that archetype; pass-throughs even with CCD on → margin or rate
  problem, in that order of suspicion.

## Step-rate probe — construction

- **Reference scene:** a stack that settles, a pendulum, a body
  rolling down an incline into a stop — chosen to expose integration
  error, contact error and friction error separately.
- **Reference run:** the highest step rate the title could plausibly
  afford; candidate runs at each rate under consideration.
- **Metric:** per-body trajectory divergence (position/rotation) at
  fixed sim-time checkpoints, reported as max and p95 against the
  reference run.
- **Decision:** the cheapest rate inside the title's recorded
  tolerance. The tolerance is a design-record number; the probe
  enforces it, never invents it.

## What the probes do not cover

Springs, bone chains, soft bodies, cloth, fluids — all outside this
skill's system. A probe pass is evidence about rigid bodies at a
step rate, and about nothing else.

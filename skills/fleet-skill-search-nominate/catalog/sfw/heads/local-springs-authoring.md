---
name: game-authoring-author-springs
description: >-
  Author and evaluate aux chains (hair / skirt / breast) with the
  project's deterministic springs runtime: the torogao-springs crate
  (branch pax/animation-g6-springs-20261211) evaluates
  ai.qompass.torogao.softbody v1 payloads as per-segment angular
  spring-dampers at fixed-step integer frames, proven deterministic
  by a SHA-256 state_hash twin-run; authoring is data —
  AuxChainSpec lists the parametric builder surface and a hand
  editor both consume. Use when adding secondary motion to a rig,
  deriving or probing a spring payload (gate-5b band discipline),
  or reviewing a springs claim. Trigger keywords: springs,
  torogao-springs, aux chain, AuxChainSpec, softbody payload,
  gate 5b, spring probe, TG-SPR, hair chain, skirt chain.
metadata:
  evidence:
    strength: self-reported
    supporting-families: 0
    maturity: unrated
  origin_lane: animation-gap-g6-20261211
  category: animation-motion
  content_label: sfw
---


# Springs Authoring — the aux-chain runtime discipline

Built 2026-12-11 (gap G-6). Record of record:
`~/workspace/animation-gap-g6-20261211/RECORD.md` (sealed
`3feef3f1…`). Crate: `torogao-springs` on torogao branch
`pax/animation-g6-springs-20261211` (tip `76e21578`, base
`ccfdbaa4`; merge-ready, **not on main** at distillation time).
usership of record: this runtime is the project's one springs
solver — the clean-room 3D programme consumes it for staging and
does not build a second solver.

References index (load on demand, not by default):
- `references/probe-and-calibration.md` — the DRAG_SHAPE
  calibration scan, gate-5b probe numbers of record, the battery
  list, and the proof artefact's fixture bindings.

Plain-English version: hair, skirt, and breast chains are not
keyframed — they are simulated by a small deterministic spring
model whose parameters come from the payload the fleet derivers
already emit. Same payload + same root motion = byte-identical
state hash, every run. Authoring a chain is writing a spec row,
not writing solver code.

## The model (and why it is this model)

Per-segment **angular spring-dampers** — the references' own
model (Hypno's `BreastSpring`/Bouncer class). Fixed-step,
integer-frame, at a declared rate. Per segment: gravity torque
`(d × ĝ)·(g·gravity_power/L)`, spring torque
`(d × rest_dir)·(stiffness · SPRING_SCALE=22)`, anchor-acceleration
pseudo-force coupled by `inert`, drag retention
`1 − drag · DRAG_SHAPE` with **DRAG_SHAPE = 0.20** (a solver
constant set by calibration scan — see the reference — never
per-payload tuning), exact Rodrigues rotation, hard per-segment
angle-limit clamp.

**The Verlet chain was built first and REJECTED on measurement**
(investigate-and-reproduce): a Verlet particle chain with
Gauss-Seidel length projection read step-response overshoot
**128%** on the breast region, pinned at the angle limits —
projection pumps energy at projection-carry 0 / 0.25 / 0.5 /
0.75, and carry 1.0 kills the swing entirely (0%). The angular
model is a clean damped oscillator per segment, monotone in
drag. Do not re-propose a Verlet chain for this runtime without
new measurements that answer that record.

Second measured defect, cured in the runtime: rest geometry
frozen from a POSED state makes the angle limit fight the pose
(chain froze at exactly 25°−18° = 6.97°). Rest geometry freezes
at build time from `ChainRest.anchor_rest`.


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/game-authoring-author-springs/SKILL.md (~1669 est. tokens)
- references/probe-and-calibration.md — 2913 bytes

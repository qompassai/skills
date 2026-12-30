---
name: dev-wgsl-redteam-attack-shaders
description: >-
  Red-team the user's own WGSL shaders: adversarial testing of
  shader inputs and execution — hostile uniforms and storage
  buffers, NaN and Inf propagation, out-of-bounds and race-prone
  access, workgroup and resource exhaustion, and validator-versus-
  driver divergence across backends. Produces an evidence-backed
  finding per attack: input, backend, observed behaviour, contract
  violated. Use when attacking your own shader tier before release,
  fuzzing shader inputs, or checking a shader that trusts host or
  user data. Trigger keywords: WGSL red team, shader fuzzing,
  hostile uniforms, NaN propagation, driver divergence, workgroup
  exhaustion.
license: MIT
metadata:
  origin_lane: language-skills-programme-20261229
---

# WGSL red team — attack your own shaders

One job: attack the user's own WGSL the way a hostile input, a
buggy host, or a divergent driver would — before a user or an
attacker finds the seam. Sheepdog posture: test your own flock's
fences. This is authorised-work only: the user's shaders, the
user's apps, on the user's machines. It composes the project
engagement family (`security-redteam-hackerone-run`,
`security-engagement-govern-run`, `security-source-first-audit-run`)
for engagement discipline and adds the shader-specific threat
model; the full attack table is in
[references/threat-model.md](references/threat-model.md).

## Threat model, in brief

A WGSL shader trusts three things it should not: (1) **values**
from the host or the user — uniforms and storage buffers are an
input surface, and any field the UI, a save file, a network peer,
or another system can influence is attacker-shaped; (2) **scale**
— workgroup sizes, dispatch counts, buffer lengths, and loop
bounds decide whether a dispatch finishes or hangs a GPU queue;
(3) **the backend** — naga validation is necessary, not sufficient:
drivers differ on NaN handling, denormals, derivative uniformity,
and out-of-bounds behaviour, so a shader can be valid, portable
on paper, and wrong or exploitable on one real driver.

## The attack pass

1. **Map the surface.** List every binding, who writes it, and
   which fields are influenceable from outside the shader's own
   crate. Uninfluenceable fields are noted and skipped; everything
   else is in scope.
2. **Hostile values.** Drive each numeric uniform/storage field
   with NaN, +Inf, -Inf, denormals, negative values where the type
   allows sign, values past the documented maximum, and zero where
   the field is a divisor, a period, or a size. Record what the
   shader outputs and what the host does with that output.
3. **Hostile structure.** Empty buffers, buffers one element short,
   indices at and past the end, aliased storage bindings where the
   host permits them, and mismatched host/WGSL layouts (reordered
   or repacked host struct) to prove the layout test actually
   catches drift.
4. **Exhaustion.** Dispatch counts and workgroup sizes at and past
   the adapter's stated limits, loops whose bound comes from a
   uniform pushed to its maximum, and per-pixel work at maximum
   uniforms — measuring wall time and queue behaviour, inside a
   bounded run with a timeout, on a test device, never in a loop
   against shared hardware.
5. **Divergence.** Run the hostile-value set on every claimed
   backend (WebGPU target first, then each fallback) and diff the
   outputs. A case that is safe on one backend and wrong on another
   is a finding naming both backends, not an average.
6. **Write findings as evidence.** Each finding states: the exact
   input, the shader and backend, the observed output (frame,
   buffer read-back, or timing), the contract line it violates,
   and the smallest reproduction. No reproduction, no finding —
   suspicion is recorded as a lead, labelled as such.

## Bounds

- Own code only, authorised engagements only; the engagement
  family's scoping rules govern anything beyond the shader tier.
- Exhaustion runs are bounded, timed out, and run on test hardware
  or a test adapter — never as an unbounded dispatch against a
  shared or production GPU.
- A finding is a defect report, not an exploit to keep: it goes
  to the owning build/testing skill as a failing adversarial case
  (`dev-wgsl-testing-write-tests`) and is fixed through TDD
  (`dev-wgsl-tdd-drive-development`).

## Gate

- The attack pass covers every in-scope binding and every claimed
  backend; coverage is listed, not asserted.
- Every finding carries its reproduction and observed evidence;
  leads are labelled leads.
- Each confirmed finding is handed off as a named adversarial test
  case for the testing suite, or explicitly closed as accepted
  behaviour with the contract updated to say so.

## Pitfalls

- **"Naga validated it, so it is safe"** — validation checks the
  language, not your values, scale, or driver. Catch: steps 2–5.
- **Testing only the values the UI can produce today** — the input
  surface is every writer of the buffer, including next year's.
  Catch: step 1 maps writers, not widgets.
- **Averaging away divergence** — safe on the dev GPU, broken on
  the user's. Catch: per-backend results, never a blended verdict.
- **Unbounded exhaustion runs** — a hung shared GPU is self-inflicted
  damage, not a finding. Catch: timeout and test hardware, always.

---
name: dev-lua-love2d-evaluate-artefacts
description: >-
  Evaluate and verify external LÖVE 11.x artefacts in Lua: pin the
  target version from conf.lua, audit the callback and save model,
  build finite deterministic probes, use fixed-step simulation where
  replay or collisions require it, and diagnose frame-rate, pixel-art,
  graphics-state, module-loading, and save-location failures. Use for
  LÖVE oracle, study, interoperability, or reproduction work involving
  main.lua, conf.lua, love.* callbacks, or a .love archive. This is
  not the estate's general LÖVE authoring guide and does not make
  LÖVE an estate product engine.
compatibility: >
  Requires a LÖVE 11.x artefact (project folder or .love archive whose conf.lua pins its target version) and the matching LÖVE runtime to run finite deterministic probes. LÖVE is an oracle, study, and interop endpoint only; starting an estate title in LÖVE requires the Owner's host ruling for that title and mechanism.
metadata:
  origin_lane: skills-sh-intake-20261218
  domain: research-and-evaluation
  language: lua
  source: >-
    Clean-room estate adaptation of concepts evaluated from
    gamedev-skills/awesome-gamedev-agent-skills love2d-core,
    Apache License 2.0, on 2026-12-18. The procedures are rewritten
    for the estate and subordinated to dev-lua-love2d-build-games; no source
    example or reference file is reproduced.
---

# LÖVE Core — oracle checks and deterministic runtime probes

## Position in the estate

LÖVE is a third-party Lua framework. Under the estate's native-tooling
doctrine it is an **oracle, study target, and interoperability
endpoint**, not the home for a new estate product. Use this skill to
inspect, reproduce, compare, or extract reliable behaviour from an
external LÖVE artefact. A separately commissioned existing LÖVE
project may also use it for maintenance. Starting an estate title in
LÖVE requires the Owner's host ruling for that title and mechanism.

`dev-lua-love2d-build-games` remains the estate's general LÖVE orientation: the
callback model, module inventory, `conf.lua`, sandboxed filesystem,
colours, packaging, and distribution. This companion adds the narrower
operational discipline that the evaluated source demonstrated well:
version pinning, a finite scripted run, fixed-step simulation,
integer pixel-art scaling, and symptom-led runtime diagnosis.

## 1. Classify before touching behaviour

1. Identify the artefact form: source folder, `.love` archive, or a
   fused executable. Record which form was actually inspected.
2. Read `conf.lua` before `main.lua`. Record the declared LÖVE
   version, save identity, window shape, and disabled modules.
3. Preserve the project's target version. Do not move examples or
   APIs between 0.10, 11.x, and a future 12.x line without a named
   porting commission.
4. Inventory the callbacks actually defined, where assets are
   created, how modules are required, and whether a test or probe
   entry point already exists.
5. Treat a `.love` file as an archive whose source is inspectable;
   do not infer protection or provenance from packaging.

The save identity is behavioural state, not a label: changing it can
orphan existing saves. Do not rename it during a diagnostic unless
the probe deliberately uses an isolated identity and the report says
so.

## 2. Static audit

Check these contracts before running anything:

- One-time resources are created during load or an explicit loader,
  not repeatedly inside update or draw.
- Simulation changes belong in update or a simulation step; draw
  renders current state and restores graphics state it changes.
- Held input is polled; discrete actions use event callbacks. A
  mismatch is a defect candidate, not a style preference.
- Every time-dependent change is examined for delta-time scaling.
- Module loading uses one canonical spelling for each module.
  Different Lua module keys can produce distinct loaded copies and
  apparently duplicated state.
- Save code uses `love.filesystem` and never executes saved data as
  code. Writes belong to the save directory, not the source folder.
- Colour values follow the target LÖVE generation; for 11.x they are
  normalized floats rather than byte values.

Use `dev-lua-luacats-write-contracts` for LuaLS configuration and
`dev-lua-tiger-style-apply-tiger-style` for the governing Lua style.

## 3. Build a finite, deterministic probe

A free-running graphical launch is weak evidence. Prefer the
project's existing harness. If none exists, design a probe as a
separate change and keep test switches out of shipping behaviour
unless the project deliberately adopts them.

A useful probe declares:

- the exact artefact and LÖVE version;
- a finite update or frame budget;
- a fixed input trace rather than incidental live key presses;
- a fixed random seed or a dedicated random generator when random
  choices affect the result;
- an isolated save identity when persistence is touched;
- a success marker, a failure marker, and the process exit status;
- any screenshot's update point, dimensions, and storage location;
- the display and audio backends used, plus surfaces not exercised.

Errors in a headless probe must surface as text and a nonzero result
rather than leaving the process waiting on an interactive error
screen. Implement that through the project's own error-handling and
probe design; do not copy a boilerplate hook blindly into production
configuration.

A screenshot proves only what is visible in that frame. It does not
prove controls, timing, audio, persistence, or performance. Report
each separately as measured, observed, or untested.

## 4. Fixed-step simulation

Use a fixed simulation step when the question depends on repeatable
physics, collisions, replay, or comparison across machines:

1. Choose the step from the artefact's own requirements and name it
   as a constant.
2. Accumulate elapsed time and consume only whole steps.
3. Bound the incoming delta and accumulated backlog so a stall cannot
   create an unbounded catch-up loop.
4. Drive the simulation from the input trace at step boundaries.
5. Keep rendering separate from simulation. Add interpolation only
   when the artefact's design calls for it; do not silently change
   its motion model.

Variable delta time remains acceptable for simple motion that does
not need replay-grade determinism. The diagnostic question decides
the mechanism.

## 5. Pixel-art presentation checks

When pixel art is blurry or uneven:

- set the image filter before creating the images, fonts, or canvases
  it is meant to affect;
- render the low-resolution scene to a canvas when that is the
  artefact's chosen presentation model;
- scale by a whole number where integer presentation is required;
- translate the camera by whole pixels;
- state the letterboxing or overflow policy when the window aspect
  does not divide evenly.

Do not repair blur by changing art assets until filtering, creation
order, scale, and camera rounding have been separated.

## 6. Symptom-led diagnosis

| Symptom | First separation to make |
|---|---|
| Speed changes with refresh rate | Find per-frame changes that are not scaled by elapsed time. |
| Tunnelling or a jump after a stall | Reproduce the stall; separate variable-step collision error from an unbounded catch-up loop. |
| Blurry pixel art | Separate filter mode, creation order, fractional scale, and fractional camera position. |
| Tint, transform, canvas, or blend leaks into later drawing | Find unrestored graphics state and unmatched transform push/pop pairs, including early returns. The graphics stack persists across frames, so a small leak can fail later. |
| A module's state appears duplicated | Compare the exact module names used at every require site. |
| A save is not in the project folder | Locate the actual save directory for the configured identity; source-folder absence is expected. |
| Memory grows while frames slow | Find fonts, images, canvases, or other resources being created repeatedly in the frame path. |
| A held key behaves like a single press, or the reverse | Separate event callbacks, polling, and key-repeat state before changing input code. |
| A scripted run hangs on an error | Determine whether the interactive error handler is waiting; make the probe path report text and exit status. |

Follow the estate bug law: reproduce first, state falsifiable
hypotheses, instrument one variable at a time, fix the confirmed
cause, and rerun the same probe. A plausible LÖVE idiom is not a
confirmed cause.

## 7. Reporting a LÖVE evaluation

Report:

- artefact form and hash when the artefact itself matters;
- declared and actual runtime versions;
- probe command or harness identity, without exposing secrets;
- input trace, seed, frame or step budget, and exit status;
- log and screenshot locations;
- display/audio backends and untested hardware;
- confirmed cause, cure, and the identical probe rerun after the cure;
- any behaviour taken only from documentation and therefore not
  runtime-verified.

## Companions

- `dev-lua-love2d-build-games` — general estate LÖVE orientation and packaging.
- `fleet-engineering-apply-workflows` — feedback-loop diagnosis, TDD at
  seams, and two-axis review.
- `dev-lua-luacats-write-contracts` — LuaCATS and LuaLS gating.
- `dev-lua-tiger-style-apply-tiger-style` — governing Lua style.
- `game-engine-capture-traps` — deterministic capture discipline for
  engine artefacts.

## Guardrails

- Preconditions: the artefact is an external LÖVE 11.x project or .love archive, its target version is pinned from conf.lua first, and the work is classified (oracle, study, interop, or reproduction) before behaviour is touched.
- Forbidden: authoring estate products in LÖVE under this skill; changing the artefact's behaviour to make a probe pass; presenting a simplified substitute runtime's behaviour as the artefact's.
- Stop conditions: the version cannot be pinned, the probe cannot be made finite and deterministic, or a symptom cannot be reproduced — the evaluation reports the gap instead of a verdict.
- Owner-escalation acts: starting an estate title in LÖVE requires the Owner's host ruling for that title and mechanism; adopting the artefact into the estate is likewise the Owner's act.

## Outputs

- Artefacts: the evaluation report: classification, static-audit findings, the finite deterministic probe and its result, fixed-step simulation findings where used, and symptom-led diagnoses with their evidence.
- Homes: the calling lane's record; probe scripts and logs kept with the evaluation's evidence, not in the artefact under study.
- Formats: a written report naming artefact, pinned version, probe, and result per finding; probes as runnable Lua scripts with fixed-step parameters stated.
- Verification: every reported behaviour was observed in a probe run against the pinned runtime, and each diagnosis traces to a reproduced symptom — untested items are labelled hypotheses.
- Failure output: the unreproduced symptom or unpinnable version named with what was tried — never a diagnosis asserted from source reading alone.

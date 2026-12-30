---
name: game-authoring-run-scenario-workflows
description: >-
  Clean-room animation-workflow families adapted from an expert-tool skill
  collection: a lead-plus-specialists pattern for Blender animation work
  (stepped blocking with pillars, late and partial splining, handle types
  as timing decisions, lip sync as rhythm before shapes, measurement-based
  review gates), sprite animation production (grid-spec sheets, frame-order
  verification, measured seam closure, one shared palette, baseline
  alignment), a concept-frame-locked 2D shot built from image cards in
  Blender (parallax layers, measured ground line, loop extracted from the
  clip's own frames), and video-to-motion capture treated as a rough,
  cleanup-needing motion source (choose the output form first, footage
  that captures well, multi-performer limits). Use when planning or
  reviewing character animation in Blender, producing sprite cycles,
  building a 2D card shot, or sourcing motion from reference video.
  Trigger keywords: blocking splining pillars, lead specialist animation,
  sprite sheet grid spec, seam closure, video to motion, mocap cleanup,
  parallax card shot.
metadata:
  evidence:
    strength: reviewer
    supporting-families: 1
    maturity: provisional
  category: animation-motion
  content_label: sfw
---


# Scenario Animation Workflows — expert families, clean-room

Four animation-workflow families, adapted as **method only** from an
expert-tool skill collection: how a lead routes work to specialists, how
Blender character animation is blocked and splined, how sprite cycles are
specified and proven, how a 2D shot is built from flat cards in Blender,
and how motion is sourced from video. The project homes are unchanged:
authoring lives in the project engines and the Blender bench, judgement
lives in `game-motion-apply-design` and `game-authoring-animate-a-character`, and this
skill supplies the workflow patterns those skills call.

**Provenance.** Adapted clean-room from scenario-labs/skills
(github.com/scenario-labs/skills, MIT, © 2026 Scenario Inc.; seat read
2026-12-16, LICENSE verified MIT from the seat's own file) — specifically
its expert-tool families (the Blender DCC family) and its sprite-animation,
Blender-2D-animation, and video-to-motion skills, re-expressed in project
terms. What was **not** adapted is named under Non-transfers and binds
every use: the paid hosted generation core is barred as load-bearing, and
none of its pointers, accounts, or filing routes appear here as routes.

**Why one skill, not several.** The four families share one scaffolding —
a lead that routes, specialists that execute one stage each, measurement
gates between stages, and a hard line between authored motion (which
ships) and generated or captured motion (which is reference or rough
input). Splitting them would duplicate that scaffolding and the exclusion
discipline four times; as sections of one skill, each family keeps its own
procedure and gates while the shared law is stated once.

## The lead-plus-specialists pattern

- **A lead skill routes; specialists execute.** The lead owns the
  execution protocol (which channel, what a stage backup is, when work
  goes headless) and the map to specialist skills: animation, rigging,
  retopology, UV and baking, export, previs, and the rest of the bench's
  crafts. A specialist never re-decides the lead's protocol; the lead
  never re-teaches a specialist's craft.
- **Work is a loop, not a script.** Build big to small; at every stage,
  turn the artefact, measure it, and fix it before adding detail. A stage
  ends with a saved backup copy that leaves the working file untouched,
  so a later stage can always restart from the last good state.
- **Channels are chosen by the work.** Interactive craft (sculpting,
  weight painting, judging a viewport) goes through the live session, one
  short idempotent step at a time, each returning a compact result. Batch
  work (renders, audits, bakes, exports) goes headless, factory-clean,
  with a failing script producing a failing exit — a headless run that
  reports success on a crashed script is a defect in the harness, not a
  result.
- **A timed-out step has an unknown outcome.** Read the scene again
  before retrying; never resend a step blind.
- **Version deltas are checked, not remembered.** The bench's Blender
  version is read at the start of the work, and any remembered operator
  or API from an older version is verified against the running build
  before it is trusted. (Project build of record: Blender 5.3 — see
  `game-3d-drive-blender-authoring-loop`.)


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/game-authoring-run-scenario-workflows/SKILL.md (~4676 est. tokens)

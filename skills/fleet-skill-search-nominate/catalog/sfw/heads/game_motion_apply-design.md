---
name: game-motion-apply-design
description: >-
  Motion-design judgement: project-normalised duration/easing tables
  (milliseconds and frames at 60 fps, distances as stage fractions), twelve
  Disney principles per project medium (2D rig, sprite/pixel art, 3D skeletal,
  cel, GIF, composite), motion-personality archetypes and brand-motion
  identity, emotion-to-motion mapping, choreography rules (three layers, the
  1/3 rules, stagger budgets, counter-motion, depth-through-speed), and the
  quality checklist as a gate list for authored clips/scenes. Use when
  choosing durations, easing families, or choreography for a beat; when a clip
  feels robotic, flat, cheap, or distracting and needs a principled fix; or
  when setting a title's motion identity. Trigger keywords: motion design,
  duration table, easing choice, Disney principles, squash and stretch,
  anticipation, follow-through, stagger budget, motion personality, emotion to
  motion, choreography, quality checklist. Companion to the animation-grammar
  atlas (measurement): its judgement layer.
metadata:
  evidence:
    strength: reviewer
    supporting-families: 2
    maturity: provisional
  category: animation-motion
  content_label: sfw
---


# Motion Design — timing, easing, principles, choreography, gates

The project's general-purpose motion-design layer: *how long, which curve, in what
order, and how do we know it's good* — for authored motion in any project medium.
Measurement lives in the animation-grammar atlas; compiler/authoring vocabulary
lives in game-motion-apply-timeline-semantics. This skill is the judgement between them.

**Provenance.** Adapted clean-room from LottieFiles' `motion-design` skill
(github.com/LottieFiles/motion-design-skill, MIT, © 2025 LottieFiles; cloned
2026-12-15 at `d77a9fc`). Every section is rewritten in project voice; tables are
re-expressed against project media, not UI widgets. The source's hosted Creator
MCP export route is **not adopted** (paid hosted route; project export is its own
pipeline). Per-section source files are named so any value can be re-checked.

**Project normalisation (applies to every table below).**
- Durations are given in **ms and frames at 60 fps** (frames = ms × 0.06, rounded;
  project-derived conversion). For cel work on twos/threes, round the frame count
  to the exposure step — never split an exposure to hit a ms figure.
- Source distances were pixels on a UI canvas. Project media have no fixed canvas,
  so distances are **fractions of the relevant stage dimension** (width for
  horizontal travel, height for vertical). The source's 100 px reference distance
  is normalised to **0.1 stage units**.
- Source element classes (tooltip, card, modal…) are mapped to project element
  classes (control feedback, panel, overlay, scene transition…). The mapping is
  by *viewer-attention weight*, not by widget type.

## 0. The decision order

Before any technical choice, in this order (source: SKILL.md + director/
core-philosophy.md, re-expressed):

1. **Emotional target** — what should the viewer feel? Drives easing, timing,
   amplitude. A beat with no emotional target is decoration; cut it or give it one.
2. **Narrative shape** — every beat is a micro-story: setup → action → resolution
   (§5). Flat motion is motion with the setup and resolution amputated.
3. **Three layers** — primary (the action the viewer follows), secondary
   (supporting richness: shadows, attached parts, props), ambient (background
   life). A beat missing layers reads flat; a beat missing its *primary* layer
   fails the gate (§7).
4. **Personality** — one archetype per title (§4), applied consistently.
5. **Then** duration, easing, properties — from the tables.

Property economy: one animated property reads direct, two reads polished,
three or more risks noise. Choose the primary property by communicative goal:
entrance/exit → position; emphasis → scale; state change → opacity + colour
(never opacity alone for an important change); direction/flow → position with
path-following rotation; depth → scale + shadow/parallax; progress → rotation
or a fill; error/alert → position shake (source: reference/property-selection.md).


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/game-motion-apply-design/SKILL.md (~6039 est. tokens)

---
name: game-design-structure-threejs-game-pack
description: >-
  The organisation of a director-and-specialist game skill pack,
  re-expressed engine-neutrally for project packs in ardor and Loaf:
  one director skill that owns scope, routing, and the consolidated
  verification pass; phase-named specialist skills loaded only when
  their phase begins; an evidence manifest that declares the captures
  a run must produce before any are taken; canvas-inspection QA that
  checks pixels, state hooks, and run identity rather than file
  existence; and a five-beat VFX choreography grammar with topology
  diversity and budget guardrails. Use when structuring a new project
  skill pack for game production, or when a pack's QA needs declared,
  checkable evidence. Trigger keywords: skill pack structure, director
  skill, specialist routing, evidence manifest, canvas inspection,
  VFX choreography, five-beat effect.
metadata:
  evidence:
    strength: reviewer
    supporting-families: 1
    maturity: provisional
  category: game-production
  content_label: sfw
---


# Game skill packs — director, specialists, declared evidence

A game-production skill pack works when three structures hold: a
director routes, specialists stay in their phase, and verification
is declared before it is run. This skill carries those structures —
plus the source pack's VFX choreography grammar — re-expressed
engine-neutrally for project packs built on ardor and Loaf. The
engine the source pack targets is not the project's authoring home;
only the organisation transfers.

**Category choice.** `game-production`, a better fit than
`animation-motion`: the trigger is organising how a game gets made
(studio process, routing, QA), which is the game-production family's
stated scope. The VFX choreography section touches motion, but one
section does not move the pack's centre of gravity.

**Provenance.** Adapted clean-room from
majidmanzarpour/threejs-game-skills
(github.com/majidmanzarpour/threejs-game-skills, MIT, (c) 2026
Majid Manzarpour; seat LICENSE verified 2026-12-16 in the linkwalk2
tranche-4 build). **Non-transfers:** the source pack's generator
skills route asset creation through paid third-party generation
APIs; those skills and every paid route are **excluded entirely**
under the project's no-spend rule — project assets come from project
tooling. The upstream installer, its scripts, and its engine code
are not copied, run, or depended on; the pack's host-engine agent
configuration files were read as data only. No upstream text,
templates, or asset kits are carried.

## 1. The director pattern

One skill in the pack is the director. Its job:

- **Own the scope call.** The requester's own words set the bar: a
  small game is not a request for the premium pipeline, and a
  request for polish is not satisfied by a first playable slice.
  The director states which bar applies before routing anything.
- **Own the route table.** A phase table names each specialist,
  what it owns, and when it is loaded. Users name the outcome; the
  director names the specialists — nobody should have to enumerate
  the pack to use it.
- **Own integration and the one verification pass.** Specialists
  report to the director; the director consolidates their results
  into a single check set sized to the change, instead of every
  specialist running its own full suite.
- **Delegate with contracts.** Independent work goes out with
  separate file ownership, an explicit input/output contract, and
  acceptance criteria; normally a lead plus at most two workers.
  Blocking integration work stays with the lead.
- **Keep the progress artefact.** Substantial builds maintain one
  living progress file: intent and constraints, decisions, completed
  work, pending items with their identifiers, known defects, and
  next actions. After any interruption it is re-read before work
  resumes, and a correction updates pending work rather than
  replacing the objective.


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/game-design-structure-threejs-game-pack/SKILL.md (~2664 est. tokens)

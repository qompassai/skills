---
name: game-engine-compose-godot-entities
description: >-
  Entity composition discipline for ardor/torogao/lumen authoring: an
  entity is an orchestrator root plus single-responsibility components
  (health, velocity, hitbox, status, input, visual sync); components
  report up by events and receive work by calls down; dependencies are
  injected explicitly, never discovered by tree position; state lives
  as child state where that is the model. Use when designing an
  entity, splitting a god-object script, or reviewing component wiring
  in a scene spec. Trigger keywords: composition, orchestrator,
  has-a, component, health component, velocity component, signal up
  method down, dependency injection.
license: Apache-2.0
metadata:
  origin_lane: skills-adaptation-20261216/tranche2-godot
  content_label: sfw
---


# Composition — orchestrator root, selfish components

## Source

Adapted in the project's own words from the `godot-composition` skill
in the primo Godot skills pack (`/home/phaedrus/.godot/skills` on
primo, a primo path), reviewed in hatch
`~/workspace/godot-skills-review-20261216/` (CENSUS.md, verdict
ADAPT-AS-SKILL, rank (c)4; its app-flavoured sibling
`godot-composition-apps` was SKIP as a near-duplicate — one skill, not
two, and this is it). Licence: none found anywhere in the source pack;
treated as most permissive under the project NO-LICENCE standard
(user ruling 2026-12-16); the terms ledger records "licence: none
found". No source prose or code copied.


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/game-engine-compose-godot-entities/SKILL.md (~1107 est. tokens)

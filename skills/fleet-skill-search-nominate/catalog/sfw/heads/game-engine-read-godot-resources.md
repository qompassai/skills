---
name: game-engine-read-godot-resources
description: >-
  Read and lower Godot Resource data in project terms: shared (flyweight)
  definitions versus per-instance copies, local-to-scene duplication,
  nested resource serialisation in .tres files, typed collections, and
  the string-ID / path discipline that census_godot_project surfaces and
  the project-scene-spec/1 lowering must preserve. Use when reading a
  studied Godot project's data, designing data containers for an ardor
  title, or deciding whether a value is a shared definition, a copy, or
  runtime-only state. Trigger keywords: Resource, RefCounted, .tres,
  local_to_scene, duplicate, flyweight, nested resource, item database.
license: Apache-2.0
metadata:
  origin_lane: skills-adaptation-20261216/tranche2-godot
  content_label: sfw
---


# Godot Resource Data Patterns — project reading and lowering guide

## Source

Adapted in the project's own words from the `godot-resource-data-patterns`
skill in the primo Godot skills pack (`/home/phaedrus/.godot/skills` on
primo, a primo path), reviewed in hatch
`~/workspace/godot-skills-review-20261216/` (CENSUS.md, verdict
ADAPT-AS-SKILL, rank (b)2). Licence: none found anywhere in the source
pack; treated as most permissive under the project NO-LICENCE standard
(user ruling 2026-12-16); the terms ledger records "licence: none
found". No source prose or GDScript is copied here — mechanisms only.


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/game-engine-read-godot-resources/SKILL.md (~1354 est. tokens)

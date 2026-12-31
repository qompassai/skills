---
name: game-engine-build-godot-tower-defense
description: >-
  Tower-defense template for ardor and boudoir: waves as data, towers
  as small state machines with named targeting priorities (first,
  last, strongest, weakest, closest) ranked by path progress,
  projectile lead prediction, throttled target acquisition, pooled
  projectiles and enemies, mazing only with path-existence validation
  before placement, and an economy with interest and early-call
  bonuses that cannot death-spiral. Use when scaffolding a TD or
  lane-defense title or reviewing its wave/targeting design. Trigger
  keywords: tower defense, wave manager, targeting priority, path
  progress, mazing, lead prediction, early call, interest economy.
license: Apache-2.0
metadata:
  origin_lane: skills-adaptation-20261216/tranche2-godot
  content_label: sfw
---


# Genre Template — Tower Defense

## Source

Adapted in the project's own words from the `godot-genre-tower-defense`
skill in the primo Godot skills pack (`/home/phaedrus/.godot/skills`
on primo, a primo path), reviewed in hatch
`~/workspace/godot-skills-review-20261216/` (CENSUS.md, verdict
ADAPT-AS-SKILL, rank (c)5, third item of the genre/loop tranche).
Licence: none found anywhere in the source pack; treated as most
permissive under the project NO-LICENCE standard (user ruling
2026-12-16); the terms ledger records "licence: none found".
Navigation-server baking specifics from the source stay Godot-side;
the transferable patterns are below. No source prose or code copied.
Boudoir link: candidate catalogue pattern — register in boudoir when
a title adopts it.


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/game-engine-build-godot-tower-defense/SKILL.md (~1187 est. tokens)

---
name: game-mechanism-curse-depth-ladder
description: >-
  Adapt a tiered persistent curse-depth mechanism with a non-consumable
  dispel-stone ladder and per-zone gauge triples, as measured in RPG
  Maker MZ data (states / skills / items / System.json variables).
  Use when a holding's data layer shows a small tiered status family
  with removeAtBattleEnd disabled, single-target state-add application
  skills with no damage formula, tier-named key items with price 0 and
  consumable=false, and gauge/exp/level variable triples with a stored
  next-level threshold variable.
metadata:
---

# Tiered curse-depth + dispel-ladder mechanism

## Measure it (data layer only, abstract labels)
1. **Depth tiers**: find the state family (e.g. "Depth Lv. 1/2/3") in
   States.json. Record: tier count, `removeAtBattleEnd`, auto-removal
   timing, `stepsToRemove`. The measured instance: 3 tiers, persistent
   past battle end, no auto-removal.
2. **Application**: skills whose only effect is a state-add (effect
   code 21) with damage type 0 — application is a pure state change,
   no HP formula. Count them and list their ids (measured: 7 skills).
3. **Dispel ladder**: key items named by tier (stars/ranks), price 0,
   `consumable: false`. The rule is tier-gated: stone tier >= depth
   lifts the curse; a weaker stone refuses and the depth is kept; the
   stone is never consumed. Measured: 5 rungs for a 3-tier curse.
4. **Zone gauges**: per-zone variable triples (gauge / experience /
   level) plus a stored next-level threshold variable pair. Level-ups
   test against the stored threshold and the remainder carries
   (measured check: 25 against threshold 10 -> 2 level-ups, gauge 5).
5. **Judgment gate**: a dedicated current-curse judgment variable gates
   scene/quest progression — rescues refuse until judgment is made.

## Build it (project idiom)
- Model depth as a bounded integer with the ceiling enforced at
  application (a 4th application on a 3-tier family is refused, not
  clamped silently).
- Dispel is a pure function of (depth, stone tier) with the stone
  retained; depth 0 dispels as a no-op success.
- Save/load is checksummed; forged states (depth above the ceiling,
  bit-flipped bodies) refuse on load. Plant the controls in the test
  suite: bit-flip, forged header, garbage.
- Test split is half validation / half adversarial, per project rule.

## Homes of record
- Reference build: `hypnosis-depth-cleanroom` (Rust, edition 2024,
  std-only, 16/16 tests) — hatch
  `~/workspace/pixel-art-re-20261220/hypnosis-night-princess/build/`,
  superseding the #385 seat build `curse-depth-core` (14/14) whose
  behaviours it carries.
- Fleet landing by fit: the state-machine idiom belongs in torogao
  (NSFW titles) and the equivalent in meister/lumen (SFW) — built in
  each org's own tree under the engine-separation doctrine, never a
  cross-org shared core.

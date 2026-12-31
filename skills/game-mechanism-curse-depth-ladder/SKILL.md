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

## Guardrails

- Preconditions: the holding's data layer (States, Skills, Items, System.json) is read as data only, with abstract labels, before any tier is counted.
- Forbidden: executing the source game's binaries to measure the mechanism (data layer only); silently clamping a fourth application on a three-tier family (it is refused); consuming the dispel stone on a successful dispel; a rescue that proceeds before the current-curse judgment variable is set.
- Stop conditions: a forged state (depth above the ceiling, bit-flipped body) loads instead of refusing, or the level-up remainder does not carry against the stored threshold - the build stops at that control with the case named.
- user-escalation acts: none by default; landing the idiom into a title's tree is a title act under the engine-separation doctrine.

## Outputs

- Artefacts: the measured mechanism record - tier count with removeAtBattleEnd and stepsToRemove, the state-add application skill ids, the dispel-ladder rungs with the tier-gated rule, the per-zone gauge, experience, and level triples with the stored threshold pair, and the judgment-gate variable - and, where built, the project-idiom model (bounded depth integer, pure dispel function, checksummed save and load).
- Homes: the record lands in the studying pass's record home the job names; the reference build of record is the hypnosis-depth-cleanroom tree named in this skill, and fleet landings go to each org's own tree, never a cross-org shared core.
- Formats: measurement in abstract labels from the data layer; level-up arithmetic stated as gauge against stored threshold with the remainder carried (the measured check, 25 against 10 gives 2 level-ups and gauge 5).
- Verification: the planted controls in the test suite - bit-flip, forged header, garbage - refuse on load, and the test split is half validation, half adversarial.
- Failure output: the control or measured case that failed named - never a mechanism record passed on the reference build's word alone.

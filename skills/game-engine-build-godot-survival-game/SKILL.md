---
name: game-engine-build-godot-survival-game
description: >-
  Survival-genre template for the engine and the tool: activity-scaled needs
  decay with gradual (never instant) starvation consequences, tiered
  tool yields, stack-and-weight inventory discipline, recipe discovery
  instead of recipe guessing, spawn safe zones, and the world-state
  separation (clock and world state held outside UI). Use when
  scaffolding a survival, gathering, or crafting title, or reviewing
  its balance tables. Trigger keywords: survival, needs, hunger,
  decay rate, crafting, recipe discovery, tool tier, safe zone,
  stack limit, weight capacity.
license: Apache-2.0
metadata:
  domain: game-development
---

# Genre Template — Survival

## Source

Adapted in the project's own words from the `godot-genre-survival`
skill in the the workstation Godot skills pack (`~/.godot/skills`
on the workstation, a the workstation path), reviewed in the authoring machine
`records/` (CENSUS.md, verdict
ADAPT-AS-SKILL, rank (c)5, second item of the genre/loop tranche; the
review noted its inventory half overlaps the pack's own inventory
skill — the inventory here is the genre-level pattern only). Licence:
none found anywhere in the source pack; treated as most permissive
under the project NO-LICENCE standard; the
terms ledger records "licence: none found". No source prose or code
copied. the tool link: candidate catalogue pattern — register in
the tool when a title adopts it.

## The systems

- **Needs decay scales with activity.** Hunger, thirst, and stamina
  drain at rates multiplied by what the character is doing (sprinting
  costs multiples of idling). A single constant drain rate makes
  activity free and waiting optimal — both wrong.
- **Empty is a warning state, not a death.** A need reaching zero
  starts gradual health loss with distinct visual and audio warnings
  and time to respond. Instant death on a timer expiring is a
  frustration mechanic, not a survival one.
- **World clock is world state.** Day/time lives in the world-state
  holder, read by UI and systems alike; a clock computed inside a UI
  script desynchronises the moment a second consumer appears.
- **Tiered tools are the progression.** Yield per hit and harvest
  time improve by tool tier (hand < stone < metal < powered), so
  advancement is felt in the core verb, gathering, not only in menus.
- **Inventory is bounded on purpose.** Stack limits and/or weight
  capacity force the carry-vs-return decision that structures a
  survival run. Item definitions are data records (id, stack limit,
  weight, consumption effects); per-instance state such as durability
  is a copy, never the shared definition (see
  `game-engine-read-godot-resources`).
- **Recipes are discovered, not guessed.** A recipe unlocks when its
  key material is first acquired (or is found as knowledge in the
  world); crafting itself is a checked transaction — verify all
  ingredients, remove them, add the result, or change nothing.
- **Safe zones are spawn rules.** No hostile spawns within a radius
  of beds/respawn anchors; the check happens at spawn selection, with
  re-selection bounded (never an unbounded retry loop).

## Performance notes for the genre

- Foliage and scatter are instanced in bulk, never one node per blade
  or stone; world chunks load asynchronously; generation and noise
  work run off the frame thread (see
  `game-engine-optimize-godot-performance`).
- Crafting and item tables are data files tuned without code changes;
  a balance constant buried in a script is a defect.

## Common failure modes

- **Tedium:** harvest times that never improve. Cure: tool tiers.
- **Clutter:** many unstackable uniques. Cure: generous stacks,
  storage, and a sink for surplus.
- **Drift:** survival with no direction. Cure: a tech tree or a
  named long goal the needs pressure pushes the player toward.

## Review checklist

- [ ] Decay rates tabulated per activity, not a single constant.
- [ ] Zero-need state gradual, warned, and survivable for a stated time.
- [ ] Clock in world state; UI only reads it.
- [ ] Tool tiers change yield and time in the data table.
- [ ] Crafting transactional; discovery rule stated per recipe.
- [ ] Safe-zone radius enforced at spawn selection, retries bounded.

## Guardrails

- Preconditions: the survival loop's long goal and needs set are named before systems are scaffolded, and balance values live in data tables, not scripts.
- Forbidden: a single constant drain rate for all activities; instant death when a need reaches zero; a world clock computed inside a UI script; crafting that removes ingredients before verifying all of them.
- Stop conditions: a recipe, tier, or spawn rule cannot be stated in its data table, or a safe-zone check needs an unbounded retry - the scaffold stops at that system with the gap named.
- user-escalation acts: none by default; registering the template as a boudoir catalogue pattern when a title adopts it is a programme act.

## Outputs

- Artefacts: the survival scaffold - activity-scaled needs and decay tables, tiered tool yield tables, item and recipe data records, safe-zone spawn rules, and the world-state holder carrying the clock.
- Homes: artefacts land in the title's own tree (ardor or boudoir) at the home the job names; balance tables land as data files tunable without code changes.
- Formats: item definitions as data records (id, stack limit, weight, consumption effects); recipes discovered by their stated unlock rule and crafted as checked transactions.
- Verification: the review checklist runs on the scaffold - decay tabulated per activity, zero-need state gradual and warned, tool tiers changing yield and time in the table, safe-zone radius enforced at spawn selection.
- Failure output: the checklist item that failed named - never a survival scaffold passed on a balance constant buried in a script.

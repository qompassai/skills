# RPG data shapes — project reference

Distilled from the upstream `rpg` material (gamedev-skills/awesome-
gamedev-agent-skills @ 47ad6542, Apache-2.0) and bound to project
content formats. The shapes below are contracts: field names are
illustrative of the project content style, and each title's format
version governs its own files. Upstream's dangling references to
sibling skills are not carried.

## Stat block

- `base`: named integer/float stats as authored.
- `derived`: named formulas referencing `base` by name — formula text
  in the data or in a formula table the data points at; never only in
  code.
- Every constant in a formula carries the labelling rule (unmeasured
  starting point, or measurement provenance).

## XP curve

- `shape`: one of linear / quadratic / piecewise, with the constants
  or breakpoints as data.
- `grants`: the content's XP sources are content data (encounters,
  quests), each with its XP value; time-to-level is computed, never
  authored.

## Damage formula record

- The stacking decision (additive / multiplicative per bonus class)
  is a field of the design record, quoted by the data file header.
- Reference builds and reference encounters are data fixtures the
  balance check consumes; changing them is a design act, recorded.

## Economy ledger shape

- Per currency: `sources` (activity, rate per intended hour) and
  `sinks` (item/service, price, expected frequency).
- The check sums both sides per intended play hour and reports the
  net; a currency missing either side fails the shape check before
  any balancing opinion is offered.

## Loot table

- Entries: item id, weight, tier. Tier names are the title's; the
  shape requires weights to be numbers in data and the table total
  computable.
- Pity/guarantee rules, where designed, are fields — not prose in a
  design doc the data never references.

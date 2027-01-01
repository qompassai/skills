---
name: game-rpg-design-numbers
license: Apache-2.0
description: RPG systems design for project titles — stats and derived values, XP and level curves, damage formulas, economy sources and sinks, loot tables — expressed as data shapes bound to project content formats and checked by a balance check implemented in Rust. Use when designing or auditing RPG numbers, when a curve or formula needs a stated shape, or when play balance is argued from impressions. Every default number is labelled an unmeasured starting point until project play data replaces it.
compatibility: Requires a Rust toolchain for the balance check and the title's shipped content data in project content formats; design records and data shapes live in the title's own tree.
metadata:
  domain: game-development
---

# RPG design — numbers as data (project)

Adapted for the project from `rpg` in
gamedev-skills/awesome-gamedev-agent-skills @ 47ad6542 (Apache-2.0) —
see [references/upstream-provenance.md](references/upstream-provenance.md).

RPG design is mostly arithmetic with opinions attached. The project
form of this discipline keeps the arithmetic inspectable: every
system is a data shape in the title's content formats, every formula
is written down with its shape justified, and a balance check in Rust
verifies the numbers do what the design claims — before anyone argues
about feel.

**The labelling rule.** Upstream's default numbers (curve constants,
drop rates, price ratios) arrive with no project measurement behind
them. In this adaptation every such number is labelled, in the data
and in any document that quotes it, as an **unmeasured starting
point**. A number loses the label only when project play data or a
balance-check run replaces it with a measured one. Quoting an
unlabelled inherited default as if it were tuned is the failure this
rule exists to prevent.

## The systems

- **Stats and derived values.** Base stats in data; derived values
  (damage, defence, crit) as named formulas over them. A derived
  value nobody can recompute by hand from the data is a defect.
- **XP and level curves.** The curve is a stated shape (linear,
  quadratic, piecewise) with its constants in data; time-to-level is
  computed from the curve and the content's XP sources, not guessed.
- **Damage formulas.** Additive vs multiplicative stacking is a
  recorded decision — it decides whether gear or level dominates, and
  it is made once, in the open.
- **Economy.** Every currency has named sources and sinks; the check
  sums them per hour of intended play. An economy with a source and
  no sink is an inflation schedule, not an economy.
- **Loot tables.** Weights in data, rarity tiers named, pity/guarantee
  rules stated where they exist. Expected-value per encounter is
  computable from the table alone.

Data shapes are specified in
[references/rpg-data-shapes.md](references/rpg-data-shapes.md).

## The balance check (Rust)

Over the title's shipped content data, the check computes:

- time-to-level along the intended path from the XP curve and the
  content's actual XP grants;
- expected damage output and time-to-kill for reference builds
  against reference encounters, from the shipped formulas;
- currency source/sink balance per intended play hour;
- loot expected value per encounter and per hour.

Deviations from the design record's stated targets are reported by
number. The check proves the numbers match the design; whether the
design is *fun* is play and the user's verdict, not the check's.

## Workflow

1. Write the system as a data shape first; the formula's shape and
   its justification go in the design record.
2. Label every inherited or invented constant an unmeasured starting
   point.
3. Run the balance check over the real content data; reconcile
   deviations by changing the design or the numbers — in the open,
   in the record.
4. Replace labels with measurements as play data arrives; a number
   that has been measured keeps its provenance (run, date, build).

## Gotchas

- **Multiplicative creep** — one multiplicative bonus is flavour;
   five stacked are an exponential the check will show you if you
   let it.
- **The orphan currency** — a currency with sources and no sink, or
   a sink priced in a currency nothing grants.
- **Curves tuned to the designer** — time-to-level computed against
   optimal play instead of the intended path's actual grants.
- **Loot tables nobody can price** — if expected value per encounter
   cannot be computed from the table alone, the table is prose, not
   data.
- **Silent defaults** — any number in the data without the unmeasured
   label or a measurement provenance is treated as an error by
   review, because it will be quoted as tuned within a week.

## Guardrails

- Preconditions: the system is written as a data shape first, with the formula's shape and justification in the design record, before any number is tuned.
- Forbidden: quoting an inherited or invented default without the unmeasured-starting-point label; arguing balance from impressions where the balance check can compute the number; a derived value nobody can recompute by hand from the data.
- Stop conditions: an economy source with no sink, or a loot table whose expected value cannot be computed from the table alone — stop and fix the shape before tuning constants.
- user-escalation: whether the design is fun is play and the user's verdict, not the check's; the check proves only that the numbers match the design.

## Outputs

- Artefacts: the design record (each system's data shape, formula shapes with justifications, and the stacking decisions), the numbers as data in the title's content formats, and the balance-check report.
- Homes: the title's own tree — design record beside the content data it governs.
- Formats: data shapes per references/rpg-data-shapes.md; the balance check's deviations reported by number.
- Verification: the Rust balance check over the shipped content data — time-to-level, time-to-kill for reference builds, source/sink balance per play hour, loot expected value per encounter and per hour.
- Failure output: deviations from the design record's stated targets, by number, reconciled in the open — never a tuned constant shipped without its label or measurement provenance.
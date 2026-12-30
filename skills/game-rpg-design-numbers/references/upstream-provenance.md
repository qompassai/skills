# Upstream provenance

- **Source:** github.com/gamedev-skills/awesome-gamedev-agent-skills,
  path `skills/disciplines/rpg/`, commit
  `47ad654288b1dfa9056d8109af64e0e337e9e4d9`.
- **Licence:** Apache License 2.0 (repo-root LICENSE, © 2026 Abhishek
  Barali and the awesome-gamedev-agent-skills contributors; repo-root
  NOTICE carries the same attribution). The licence text is carried
  in this bundle as `LICENSE`. This bundle is a modified work;
  adaptation changes are listed below, per Apache-2.0 §4.
- **Review of record:** hatch
  `~/workspace/skill-batch4-20261219/REVIEW-rpg.md` (verdict ADAPT);
  staging copy with SHA-256 inventory in
  `~/workspace/skill-batch4-20261219/sources/rpg/FETCH.md`.

## Kept

The systems coverage — stats/derived values, XP curves, damage
formulas with the additive-vs-multiplicative decision, economy
sources and sinks, loot tables — and the instinct that all of it is
data that can be checked.

## Project changes

1. **Data shapes bound to project content formats**, specified as
   contracts in references/rpg-data-shapes.md.
2. **The balance check is implemented in Rust** over shipped content
   data (time-to-level, time-to-kill, source/sink sums, loot expected
   value), replacing upstream's informal review.
3. **Every default number labelled** an unmeasured starting point
   until project play data replaces it; quoting one as tuned is named
   as the failure mode.
4. **Dangling sibling references dropped/re-pointed**; upstream
   pointed at skills absent from the project.
